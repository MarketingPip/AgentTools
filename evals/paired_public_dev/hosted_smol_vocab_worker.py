"""Fixed vocab-only observer for public authored AgentTools Smol DEV smoke.

No generation; tokenize authored prompts and classify sampled IDs from the exact collector.
"""
import ctypes as c
import importlib.util
import os
from pathlib import Path
import sys

def gate(ok,code):
    if not ok:raise ValueError(code)

def main():
    gate(sys.platform=="linux" and os.geteuid()!=0 and len(sys.argv) in (5,6),"WORKER_ARGUMENTS")
    mode,rootarg,modelarg,collectorsha=sys.argv[1:5]
    gate(mode in ("tokenize","pieces") and (len(sys.argv)==5 if mode=="tokenize" else len(sys.argv)==6),"WORKER_MODE")
    here=Path(__file__).resolve().parent;collector=here/"hosted_smol_public_dev.py"
    # Exact pinned sibling is the sole intentionally imported module under Python -I -S -B.
    import hashlib
    gate(collector.resolve(strict=True)==collector and collector.is_file() and collector.stat().st_size<=131072,"WORKER_COLLECTOR_PATH")
    fd=os.open(collector,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        with os.fdopen(fd,"rb",closefd=False) as f:raw=f.read(131073)
    finally:os.close(fd)
    gate(len(raw)<=131072 and hashlib.sha256(raw).hexdigest()==collectorsha,"WORKER_COLLECTOR_HASH")
    spec=importlib.util.spec_from_file_location("agenttools_public_dev_helpers",collector)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    root=Path(rootarg);model=Path(modelarg)
    gate(root.resolve(strict=True)==root and root.name=="llama-b13368" and model.resolve(strict=True)==model and model.parent==root.parent and model.name==module.MODEL_NAME,"WORKER_PATHS")
    gate(module.identity_dir(root.parent) and module.identity_dir(root),"WORKER_OWNED")
    model_before=module.file_record(model,module.MODEL_SIZE)
    gate(model_before["bytes"]==module.MODEL_SIZE and model_before["sha256"]==module.MODEL_SHA,"WORKER_MODEL")
    gate(os.environ.get("LD_LIBRARY_PATH")==str(root) and c.sizeof(c.c_void_p)==8 and c.sizeof(c.c_int)==4 and c.sizeof(c.c_bool)==1 and os.uname().machine=="x86_64","WORKER_ABI_PLATFORM")
    class ModelParams(c.Structure):
        _fields_=[
            ("devices",c.c_void_p),("tensor_buft_overrides",c.c_void_p),
            ("n_gpu_layers",c.c_int32),("split_mode",c.c_int),("load_mode",c.c_int),("lazy_mode",c.c_int),("main_gpu",c.c_int32),
            ("tensor_split",c.c_void_p),("progress_callback",c.c_void_p),("progress_callback_user_data",c.c_void_p),("kv_overrides",c.c_void_p),
            ("vocab_only",c.c_bool),("check_tensors",c.c_bool),("use_extra_bufts",c.c_bool),("no_host",c.c_bool),("no_alloc",c.c_bool),("load_mtp",c.c_bool)]
    expected={"devices":0,"tensor_buft_overrides":8,"n_gpu_layers":16,"split_mode":20,"load_mode":24,"lazy_mode":28,"main_gpu":32,
        "tensor_split":40,"progress_callback":48,"progress_callback_user_data":56,"kv_overrides":64,"vocab_only":72,"check_tensors":73,
        "use_extra_bufts":74,"no_host":75,"no_alloc":76,"load_mtp":77}
    offsets={name:getattr(ModelParams,name).offset for name,_ in ModelParams._fields_}
    gate(c.sizeof(ModelParams)==80 and c.alignment(ModelParams)==8 and offsets==expected,"WORKER_STRUCT_LAYOUT")
    gpath=(root/"libggml.so").resolve(strict=True);lpath=(root/"libllama.so").resolve(strict=True)
    gate(gpath.parent==root and lpath.parent==root,"WORKER_LIB_PATH")
    gid=module.file_record(gpath,128*1024*1024);lid=module.file_record(lpath,128*1024*1024)
    ggml=c.CDLL(str(gpath),mode=c.RTLD_GLOBAL);lib=c.CDLL(str(lpath),mode=c.RTLD_GLOBAL)
    def bind(obj,name,args,result):
        f=getattr(obj,name);f.argtypes=args;f.restype=result;return f
    load_backends=bind(ggml,"ggml_backend_load_all_from_path",[c.c_char_p],None)
    reg_count=bind(ggml,"ggml_backend_reg_count",[],c.c_size_t)
    init=bind(lib,"llama_backend_init",[],None);free_backend=bind(lib,"llama_backend_free",[],None)
    version=bind(lib,"llama_version",[],c.c_char_p)
    defaults=bind(lib,"llama_model_default_params",[],ModelParams)
    load_model=bind(lib,"llama_model_load_from_file",[c.c_char_p,ModelParams],c.c_void_p)
    free_model=bind(lib,"llama_model_free",[c.c_void_p],None)
    get_vocab=bind(lib,"llama_model_get_vocab",[c.c_void_p],c.c_void_p)
    n_tokens=bind(lib,"llama_vocab_n_tokens",[c.c_void_p],c.c_int32)
    is_eog=bind(lib,"llama_vocab_is_eog",[c.c_void_p,c.c_int32],c.c_bool)
    tokenize=bind(lib,"llama_tokenize",[c.c_void_p,c.c_char_p,c.c_int32,c.POINTER(c.c_int32),c.c_int32,c.c_bool,c.c_bool],c.c_int32)
    piece=bind(lib,"llama_token_to_piece",[c.c_void_p,c.c_int32,c.POINTER(c.c_char),c.c_int32,c.c_int32,c.c_bool],c.c_int32)
    bos=bind(lib,"llama_vocab_bos",[c.c_void_p],c.c_int32)
    eos=bind(lib,"llama_vocab_eos",[c.c_void_p],c.c_int32)
    eot=bind(lib,"llama_vocab_eot",[c.c_void_p],c.c_int32)
    v=version();gate(type(v) is bytes and 0<len(v)<=128,"WORKER_VERSION")
    load_backends(os.fsencode(root));gate(reg_count()>0,"WORKER_EXPLICIT_BACKEND");init();mp=None
    try:
        params=defaults()
        params.n_gpu_layers=0;params.vocab_only=True;params.check_tensors=False;params.no_host=False;params.no_alloc=False;params.load_mtp=False
        gate(not params.tensor_buft_overrides and not params.kv_overrides and not params.devices and not params.tensor_split,"WORKER_PARAM_POINTERS")
        mp=load_model(os.fsencode(model),params);gate(bool(mp),"WORKER_MODEL_LOAD")
        vocab=get_vocab(mp);gate(bool(vocab),"WORKER_VOCAB")
        size=n_tokens(vocab);gate(0<size<=200000,"WORKER_VOCAB_SIZE")
        def validate_id(token):
            gate(type(token) is int and 0<=token<size,"WORKER_TOKEN_RANGE")
        tokenizer_counts=[]
        gate(module.PROMPT_TOKEN_CAP==384 and module.CONTEXT_TOKEN_CAP==512,"WORKER_FIXED_TOKEN_CAPACITY")
        def encode(name,text,output_cap):
            b=text.encode("utf-8");arr=(c.c_int32*module.PROMPT_TOKEN_CAP)()
            n=tokenize(vocab,b,len(b),arr,module.PROMPT_TOKEN_CAP,False,True)
            receipt=module.token_count_record(name,b,output_cap,n)
            # Durable outer terminal stream retains this marker even on rejected native count.
            sys.stderr.buffer.write(b"\nAGENTTOOLS_TOKENIZE_COUNT "+module.canon(receipt));sys.stderr.buffer.flush()
            tokenizer_counts.append(receipt)
            gate(receipt["accepted"] is True,"WORKER_TOKENIZE_BOUND")
            ids=list(arr[:n])
            for token in ids:validate_id(token)
            return ids
        def piece_bytes(token,special):
            validate_id(token);buf=(c.c_char*4096)()
            n=piece(vocab,token,buf,4096,0,special);gate(0<=n<=4096,"WORKER_PIECE_BOUND")
            return bytes(buf[:n]).hex()
        def row(i,t):
            validate_id(t)
            return {"index":i,"id":t,"is_eog":bool(is_eog(vocab,t)),"piece_false_hex":piece_bytes(t,False),"piece_true_hex":piece_bytes(t,True)}
        prompts={name:encode(name,module.prompt(user),cap) for name,user,cap in module.FIXTURES}
        special_ids={"bos":bos(vocab),"eos":eos(vocab),"eot":eot(vocab)}
        control=set(x for x in special_ids.values() if 0<=x<size)
        control.update(prompts["U1"][:12])
        controls=[row(i,t) for i,t in enumerate(sorted(control))]
        libc=c.CDLL(None,use_errno=True);aux=bind(libc,"getauxval",[c.c_ulong],c.c_ulong)
        c.set_errno(0);secure=aux(23);error=c.get_errno()
        out={"mode":mode,"model_sha256":model_before["sha256"],"vocab_size":size,"library_version":v.decode("ascii"),
             "native_abi":{"size":c.sizeof(ModelParams),"alignment":c.alignment(ModelParams),"offsets":offsets},
             "security_observation":{"at_secure":secure,"errno":error,"uid":os.getuid(),"euid":os.geteuid(),"gid":os.getgid(),"egid":os.getegid(),"scope":"own observer only"},
             "libs":{"ggml":gid,"llama":lid},"special_ids":special_ids,"controls":controls,
             "tokenizer_counts":tokenizer_counts,"prompt_id_sha256":{name:module.sha(module.canon(ids)) for name,ids in prompts.items()}}
        if mode=="tokenize":out["prompt_tokens"]=prompts
        else:
            inp=Path(sys.argv[5]);gate(inp.parent==root.parent and inp.name=="observed-ids.json","WORKER_FIXED_IDS_FILE")
            raw,record=module.read_regular(inp,32768);data=module.parse(raw)
            gate(set(data)==set(prompts),"WORKER_PIECE_TASK_KEYS")
            output={}
            caps={name:cap for name,_,cap in module.FIXTURES}
            for name,user,cap in module.FIXTURES:
                ids=data[name];gate(type(ids) is list and 1<=len(ids)<=caps[name],"WORKER_PIECE_TASK_BOUND")
                output[name]=[row(i,t) for i,t in enumerate(ids)]
            out["pieces"]=output;out["observed_ids_file"]=record
        out["maps"]=module.mapped_witness(os.getpid(),Path(sys.executable).resolve(strict=True),root,model)
        gate(module.file_record(model,module.MODEL_SIZE)==model_before and module.file_record(gpath,128*1024*1024)==gid and module.file_record(lpath,128*1024*1024)==lid,"WORKER_FINAL_CUSTODY")
    finally:
        if mp:free_model(mp)
        free_backend()
    data=module.canon(out);gate(len(data)<=65536,"WORKER_OUTPUT_BOUND");sys.stdout.buffer.write(data);sys.stdout.buffer.flush()
if __name__=="__main__":
    main()
