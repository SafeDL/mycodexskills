# Vendor notes (public / class-level)

Background snapshot inherited from the file service. Verify time-sensitive claims with current primary sources if needed. These notes do not authorize any third-party submissions. Executable names in external sources refer to separate projects. Use [the service API](service-api.md) to check local capability.

## Anthropic / Claude

- **Embedded text watermarks** at model level (imperceptible; survive copy-paste). Public description matches **statistical token-sampling** class, not only Unicode.
- **C2PA Content Credentials** on supported files (e.g. PNG, JPEG, SVG).
- Models launched on/after **2026-08-02**: marking at launch; older models in transition; **worldwide**.
- Detection APIs for third parties: described as forthcoming.
- Caveats: mark ⇒ may have been processed by Claude; no mark ≠ human-only; proofreading can stamp human text.

Source: [How Claude marks AI-generated content](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content).

## Google Gemini / SynthID-Text

- Nature 2024 paper: *Scalable watermarking for identifying large language model outputs* (SynthID-Text).
- **Generative watermarking**: modifies next-token sampling (Tournament sampling); detection uses a scoring function + key; no need for the LLM at detect time.
- Paper also taxonomizes:
  - **Edit-based** (Unicode / synonym rules) → our Layer A (+ Layer B for synonyms)
  - **Data-driven / backdoor** (trigger phrases) → **out of scope**
  - **Generative** (sampling) → Layer B best-effort
- Productionized in Gemini-scale systems; open research code exists, but **production keys are not public** — this skill does **not** ship a SynthID detector.
- **Retired from the API (Aug 2026):** Google confirmed the Generative Language API no longer watermarks text output and DETECT_TEXT_WATERMARK is rejected on current (3.x) models; "native text watermarking is not planned at the moment" ([Google AI forum](https://discuss.ai.google.dev/t/does-gemini-api-text-output-carry-synthid-watermarking-gemini-2-5-flash-lite-gemini-3-1-flash-lite-eu-ai-act-art-50-2/177241/2)). The gemini-synthid-text detector was **removed** for this reason; a vendor detector can be re-added (e.g. via Vertex AI) if Google exposes detection again.
- Optional external verification harness: [`THU-BPM/MarkLLM`](https://github.com/THU-BPM/MarkLLM) (Apache-2.0) reimplements SynthID-Text among other schemes with configurable keys; wired as `detect_text_watermark.py` / `rewrite_text.py --markllm-scheme`. Same-config-only — it verifies a mark you generated under a known config, not Google's production keying.
- Optional external reference: [`aloshdenny/reverse-SynthID`](https://github.com/aloshdenny/reverse-SynthID) provides a reverse-engineered pixel-domain scorer. It is **not bundled** here, is best-effort, and is under a non-commercial Research License; it is not the official Google detector.
- For optional image research backends see [MarkDiffusion](markdiffusion.md).

## Mistral / Keyrings + TextOrca (since 2026-12-02)

- **Output marking, two layers:** a statistical text/speech **watermark** plus
  signed **C2PA Content Credentials** on supported files (PDF, PNG, JPEG, WAV,
  MP3, FLAC, …). Generated images use a third-party provider that adds its own
  marking. Vibe marks eligible outputs always on, but the **Vibe CLI does not
  watermark text**. Studio and the API are **off by default**; the API opts
  in per request with `"watermarking": true`. OCR, speech-to-text, source code,
  and uploaded content are not marked. Opus, PCM, and streamed speech carry the
  watermark but no Content Credentials.
- **Keyrings** (text watermark): distortion-free sampling. Each token is drawn
  with the Gumbel-max trick using Gumbel noise from a secret PRF keyed on the
  preceding tokens, so each step keeps the model's exact next-token law. A bank
  of `L` keyrings × `m` keys samples one hidden keyring per request, restoring
  diversity across repeated prompts; optional Gaussian-copula mixing trades a
  little detection power for more diversity. Supports speculative decoding; the
  guarantees are machine-checked in Lean 4 + Mathlib.
- **TextOrca** (detector): returns a grounded conservative p-value (weighted
  sum of exponentials with a closed-form tail), needs no calibration, and also
  scores TextSeal outputs. Mistral reports 91–95% detection at 0.1% FPR on
  256-token outputs, ahead of SynthID-Text, textGrain, and TextSeal-2 at matched
  diversity cost.
- **Verification:** `POST https://api.mistral.ai/v1/watermarking/detect` with a
  text JSON body or one multipart `file` (exactly one, no other fields).
  Returns `watermarked` and `metadata_valid` (each a string: `"true"`,
  `"false"`, or empty/null when it does not apply or the check could not run —
  for example, unreadable PDF text) plus reasons that explain the verdict. API
  key required, not billed. The public page `https://mistral.ai/verify` checks
  a file for both layers without a key; for text it reads only a PDF. The API
  checks only Serverless and Private Cloud output — it cannot check self-hosted
  content signed with your own keys.
- **C2PA caveat:** generic C2PA tools may show Mistral Content Credentials as
  "untrusted" when the signer is not on the C2PA trust list. That does not mean
  the manifest is invalid; Mistral's own API trusts Mistral signatures. C2PA
  tools read metadata only and cannot detect the watermark.
- **Open-weight models:** watermarking is a property of the inference engine,
  not the weights. Mistral implemented Keyrings in vLLM; other engines
  (vLLM-Omni, SGLang) ship their own schemes.
- Verify the metadata and text channels separately. A negative result is inconclusive outside the scope of the detector.

Source: [Keyrings and TextOrca](https://mistral.ai/news/keyrings-textorca-watermark/),
[content authenticity announcement](https://mistral.ai/news/content-authenticity/),
[output-marking docs](https://docs.mistral.ai/resources/ai-act-output-marking),
[API usage](https://docs.mistral.ai/inference/watermarking).

## OpenAI / ChatGPT

- Public provenance often surfaces as **labels**, **C2PA / Content Credentials** on some media exports, and product UI disclosure — not a fully public text-sampling watermark spec comparable to SynthID-Text.
- Treat **file metadata / C2PA** as in-scope when present; treat any **unpublished** text watermark as the same statistical class → Layer B only, best-effort.
- Do not invent algorithm claims.

## Open-weight / open-LLM (Kirchenbauer-style)

- Classic green-list / red-list sampling bias (Kirchenbauer et al.) and variants.
- Detectable with the **key** and tokenizer; removal still relies on heavy paraphrase or regeneration.
- Optional external harness: `MarkLLM` (`detect_text_watermark.py --scheme kgw`) reproduces KGW detection under a config you control, for controlled before/after experiments.

See [text editing](text-cleaning.md) for local processing and [metadata handling](metadata-cleaning.md) for file operations.
