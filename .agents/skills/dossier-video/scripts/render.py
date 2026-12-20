"""Local English evidence cards. No URL is fetched. Requires a new output directory."""
import argparse
import json
import shutil
import subprocess
import tempfile
import textwrap
from pathlib import Path
from urllib.parse import urlsplit


def validate(data):
    def field(obj, key, limit=500):
        s = obj.get(key) if isinstance(obj, dict) else None
        if not isinstance(s, str) or not s.strip() or not s.isprintable() or len(s) > limit:
            raise ValueError(f"invalid {key}")
        return s

    for key in ("question", "cutoff", "alternative", "search", "limits"):
        field(data, key)
    shots = data.get("shots")
    if not isinstance(shots, list) or not 1 <= len(shots) <= 8:
        raise ValueError("expected 1 to 8 shots")
    sources = data.get("sources")
    if not isinstance(sources, dict):
        raise ValueError("missing sources")
    for shot in shots:
        src = sources.get(field(shot, "source", 6))
        if not src:
            raise ValueError("unknown source")
        url = urlsplit(field(src, "url"))
        if url.scheme != "https" or not url.hostname or url.username is not None:
            raise ValueError("invalid source URL")
        field(src, "locator", 65)
        field(src, "record")
        if field(shot, "kind") not in ("record", "inference"):
            raise ValueError("unsupported evidence type")
        field(shot, "title", 36)
        field(shot, "label", 32)
        field(shot, "speech", 170)


def card(shot, locator, number, count, path):
    from PIL import Image, ImageDraw, ImageFont
    image = Image.new("RGB", (1280, 720), "#102936")
    draw = ImageDraw.Draw(image)
    accent = "#f7ba74" if shot["kind"] == "inference" else "#75ded0"

    def line(y, value, size, color="white", bold=False):
        font = ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)
        if draw.textlength(value, font=font) > 1120:
            raise ValueError(f"shorten shot {number} to fit")
        draw.text((80, y), value, font=font, fill=color)

    line(62, f"DOCUMENT FILES     /     {number:02} OF {count:02}", 22, accent, True)
    draw.line((80, 117, 1200, 117), "#436374", 2)
    line(161, shot["label"].upper(), 28, accent)
    line(213, shot["title"], 66, bold=True)
    lines = textwrap.wrap(shot["speech"], width=48)
    if len(lines) > 5:
        raise ValueError("shorten narration")
    for i, value in enumerate(lines):
        line(335 + 48*i, value, 38, "#d5e6ee")
    draw.line((80, 609, 1200, 609), "#436374", 2)
    line(634, f"{shot['kind'].upper()}   /   {shot['source']}   /   {locator}", 23, accent)
    image.save(path)


def render(data, out):
    validate(data)
    if out.exists():
        raise ValueError("choose an unused output directory")
    out.mkdir(parents=True)
    (out / "dossier.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    if shutil.disk_usage(out).free < 64 * 1024**2:
        raise ValueError("low disk, kept dossier only")
    with tempfile.TemporaryDirectory(dir=out) as work:
        tmp = Path(work)

        def run(*argv):
            return subprocess.check_output(argv, cwd=tmp, timeout=90, text=True)

        def ff(*args):
            return run("ffmpeg", "-nostdin", "-v", "error", "-xerror", *args)

        shots = data["shots"]
        clips = []
        for n, shot in enumerate(shots, 1):
            src = data["sources"][shot["source"]]
            card(shot, src["locator"], n, len(shots), tmp / "frame.png")
            (tmp / "voice.txt").write_text(shot["speech"], encoding="utf-8")
            clip = f"shot{n}.mp4"
            ff("-threads", "1", "-loop", "1", "-framerate", "24", "-i", "frame.png",
               "-f", "lavfi", "-i", "flite=textfile=voice.txt:voice=slt",
               "-af", "apad=pad_dur=0.6", "-ar", "48000", "-c:a", "aac",
               "-c:v", "libx264", "-threads", "2", "-preset", "ultrafast",
               "-pix_fmt", "yuv420p", "-shortest", clip)
            clips.append(f"file {clip}\n")
            print(json.dumps({"shot": n, "source": shot["source"], "event": "encoded"}), flush=True)
        (tmp / "list.txt").write_text("".join(clips), encoding="ascii")
        ff("-f", "concat", "-i", "list.txt", "-c:v", "copy", "-af", "asetpts=N/SR/TB", "-c:a", "aac", "-movflags", "+faststart", "draft.mp4")
        info = json.loads(run("ffprobe", "-v", "error", "-of", "json", "-show_entries",
                              "stream=codec_name,width,height,duration", "draft.mp4"))["streams"]
        streams = {s["codec_name"]: s for s in info}
        video = streams["h264"]
        if (video["width"], video["height"]) != (1280, 720):
            raise ValueError("unexpected resolution")
        if abs(float(video["duration"]) - float(streams["aac"]["duration"])) > 1:
            raise ValueError("audio/video drift")
        ff("-i", "draft.mp4", "-map", "0:v", "-map", "0:a", "-f", "null", "-")
        (tmp / "draft.mp4").rename(out / "preview.mp4")
        print(json.dumps({"event": "decoded", "streams": info}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    render(json.loads(args.packet.read_text(encoding="utf-8")), args.out)
