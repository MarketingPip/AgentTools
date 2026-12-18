# Optional local model reviewer

Use this prompt only for subjective comparisons when you already have an approved local model endpoint. Do not send secrets, hidden prompts, raw customer data or unpublished sources. Automatic checks remain authoritative for correct numbers, existing artifacts, passing tests and supported devices.

> You are a blinded evaluator. Read the task, the fixed rubric and outputs A and B. Ignore which system produced which output. For each criterion report pass/fail/unclear and one observable supporting detail. Do not reward length or style unless the rubric asks. If both pass, return tie. If evidence is missing, return unclear instead of guessing. Format the result as JSON containing per-criterion statuses and a short verdict. Do not invent extra criteria.

Calibrate first with known bad and known good outputs and swap ordering. Compare the judge to independent review. If it disagrees with a verified artifact or objective oracle, use the oracle and record the disagreement. Log the local model/version and decoding settings. This reviewer is a procedure, not a claim that a local model was used for the checked-in pilot.
