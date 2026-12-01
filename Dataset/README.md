---
license: apache-2.0
pretty_name: Nandi synthetic complaints (Indian languages and Hinglish)
task_categories:
  - text-classification
language: [hi, en, bn, ta, te, mr, gu, kn, ml, pa, ur, or]
size_categories:
  - 100K<n<1M
tags:
  - synthetic
  - complaint-classification
  - grievance-redressal
  - ticket-routing
  - urgency-detection
  - indic
  - indian-languages
  - hinglish
  - code-mixed
  - banking
  - insurance
  - telecom
configs:
  - config_name: default
    data_files:
      - split: train
        path: train.jsonl
      - split: test
        path: test.jsonl
---

# Nandi synthetic complaints: 119k labelled complaints in 13 Indian languages and Hinglish

**A fully synthetic dataset of customer complaints and non-complaints written in Hindi, Hinglish, 10 other Indian languages
and English, each labelled with one of 53 categories and an urgency level (P1/P2/P3).** The categories follow the
complaint lists of India's regulators and grievance systems: RBI (banking), IRDAI (insurance), CPGRAMS (central
government services), telecom and the National Consumer Helpline, plus "not a complaint".

This is the training and test data of [Nandi](https://huggingface.co/LatentAILabs/nandi-grievance-indic), an open complaint
router, with one change: **real company names were replaced with placeholders after training** (see below).

- **116,199 training rows**, written by Gemma 4 (26B-A4B and 31B, Apache-2.0).
- **2,985 test rows**, written by a different model (Qwen3.6-35B-A3B, Apache-2.0), with channels and personas held out
  from training, and checked by Gemma.
- **Every text is synthetic.** No real complaint, customer, production or CRM data is in this dataset.
- **No text in this dataset was written by a proprietary model.** Writers and labellers are open-weights models only.
  The name-replacement rules (below) were written as code, with AI coding assistance, and insert formulaic placeholders.
- Apache-2.0, free for commercial use.

**Read this before you use it.** The texts were written by LLMs to a recipe. They are cleaner, longer and more explicit
than real complaints, and the labels come from the recipe and from two models agreeing, not from humans. A model
trained on this data alone scored **0.93 accuracy on this test set but about 0.63 on real public posts**
([details](https://huggingface.co/LatentAILabs/nandi-grievance-indic#evaluation)). Use it to train or pre-train, and
evaluate on real text before you rely on the result.

## Example

```json
{"id": "s2001_20578",
 "text": "Hi sir. Telco B broadband pichle 3 din se band hai. Technician bol kar nahi aa raha. ...",
 "category": "tel.broadband_internet", "domain": "tel", "urgency": "P1",
 "language": "hinglish", "channel": "chat_message", "persona": "a homemaker", "tone": "frustrated",
 "generation": "scenario", "writer": "gemma-4-26b-a4b-it", "checker_urgency": "P1", "p1_consistent": true}
```

```python
from datasets import load_dataset
ds = load_dataset("LatentAILabs/nandi-grievance-synthetic")
```

## Fields

| Field | Meaning |
|---|---|
| `id` | row id (`s2`/`s3`: scenario rows, `f5`-`f7`: free-text rows, `t9`: test rows) |
| `text` | the complaint or non-complaint |
| `category` | one of 53 categories (full list in `categories.json`, with descriptions and official mappings) |
| `domain` | `bank`, `ins`, `gov`, `tel`, `con` or `none` |
| `urgency` | `P1` (act now), `P2` (an official turnaround or a promise was missed), `P3` (routine; every non-complaint) |
| `language` | ISO 639-1 code (`hi`, `en`, `bn`, `ta`, `te`, `mr`, `gu`, `kn`, `ml`, `pa`, `ur`, `or`) or `hinglish` (Hindi-English code-mixed, mostly in Roman script) |
| `channel` | the kind of message: app review, tweet, social post, chat, email, forum post, formal letter, ombudsman form, helpline call; the test set adds portal forms and IVR transcripts |
| `persona`, `tone` | the writer persona and tone the generator was asked for |
| `generation` | `scenario` (code chose the category and facts, the LLM wrote the text) or `free` (freer text, labelled by two teachers) |
| `writer` | the model that wrote the text |
| `checker_urgency` | the urgency a second model gave the text without seeing the label |
| `p1_consistent` | `false` when the checker contradicts the label where it matters for P1 (a P1 row it does not see as P1, or a P3 row it sees as P1). Nandi was trained only on `true` rows |

## How it was made

1. **Scenario rows (78,878).** Code chose the category, the timing facts (when the money left, whether a deadline had
   passed), the history, the language, channel and persona, then Gemma 4 26B-A4B wrote the message. Qwen3.6 read each
   text blind and gave it a category; rows where it disagreed with the scenario's category were dropped.
2. **Free rows (37,321).** Gemma 4 (26B-A4B and 31B) wrote freer text, closer to real reviews and tweets, including
   non-complaints such as praise, questions, news, opinions and chit-chat. Two teachers (Gemma 4 31B and Qwen3.6)
   labelled each text; only rows where both agreed on the category, and did not disagree about P1, were kept.
3. **Test rows (2,985).** Written by Qwen3.6 with held-out channels and personas, labelled by the scenario and checked
   by Gemma. 625 rows where the checker disagreed are not included.

Labels are therefore "scenario-designed or teacher-labelled, LLM-written, cross-checked by a second model". Expect
some label noise, especially between neighbouring categories and on urgency.

## What was changed for this release

- **Real company names replaced.** Many texts named a real company (the generator was given real banks, insurers,
  telecom operators, apps and airlines). Because these complaints are invented, each company name was
  replaced with a placeholder of the same kind, used consistently: `Bank A`-`Bank W`, `Insurer A`-`I`,
  `Life Insurer A`-`F`, `Health Insurer A`-`C`, `Telco A`-`E`, `Broadband A`-`C`, `PayApp A`-`F`, `Lender A`-`C`,
  `Shop A`-`G`, `FoodApp A`-`B`, `QuickApp A`-`D`, `Airline A`-`F`, `TravelApp A`-`E`, `HotelApp A`, `BusApp A`,
  `CabApp A`-`C`, `PhoneBrand A`-`F`, `GasCo A`-`C`, `Hospital A`-`E` and similar. Handles, hashtags, e-mail
  addresses and the common native-script spellings were replaced too. In total 33,360 of 119,184 rows (28%) were
  changed by name, handle, phone or e-mail replacement.
  **Government departments, agencies and portals were kept** (for example EPFO, UIDAI, Indian Railways, IRCTC,
  CPGRAMS, the Income Tax Department): they are the public bodies these grievance systems cover, and the category
  depends on them. A few rare spellings may have been missed.
- **Phone numbers** that were not already a standard dummy value were replaced with `98765 43210`. Other identifiers in
  the texts are masked (`XXXX5678`) or dummy values.
- Generation metadata (scenario facts, prompts, teacher outputs) is not included.

**Effect on the test numbers.** Nandi was trained and scored before the names were replaced. Re-scored with the
published weights, it gets almost the same results on the released test set as on the original:

| Nandi on the synthetic test | Original text | Released text |
|---|---|---|
| Category accuracy | 0.931 | 0.932 |
| Category macro-F1 | 0.911 | 0.912 |
| Top-3 accuracy | 0.971 | 0.971 |
| Non-complaints routed to a category | 6.8% | 6.8% |

2,963 of 2,985 predictions are identical. P1 recall is 0.955 on the 426 `p1_consistent` P1 rows of the released test
(the rows the model card uses) and 0.934 on all 457 P1 rows of the original text; the difference is the row set, not
the names.
(The model card's 0.929 was computed in bfloat16 on GPU; these runs use the published float32 weights.)

## Statistics

- **Train:** gov 31,863, bank 27,140, ins 18,822, none 15,902, con 12,687, tel 9,785. Urgency P3 56,747, P2 34,814,
  P1 24,638. All 53 categories, 195 to 15,902 rows each.
- **Languages (train):** Hinglish 22,047, English 16,422, Hindi 14,997, Marathi 8,019, Bengali 7,892, Tamil 7,798,
  Telugu 7,513, Urdu 5,596, Malayalam 5,510, Gujarati 5,154, Kannada 5,124, Odia 5,098, Punjabi 5,029.
- **Test:** 2,985 rows, all 53 categories (2 to 382 rows each), 382 non-complaints, 457 P1.

## Checks

- **No overlap with real evaluation data.** Every text was compared with the 3,126 private real-post texts used to
  evaluate Nandi (public reviews, forum posts and public tweets): 0 exact duplicates, 0 near-duplicates (character
  5-gram Jaccard above 0.6).
- **Duplicates.** 23 training texts are exact repeats of another training text (20 distinct texts); they are kept,
  as Nandi was trained on them. No test text repeats or appears in train.
- **Personal data.** A pattern scan for phone, Aadhaar, PAN, card, IFSC and e-mail formats finds only dummy or masked
  values (for example `1234-5678-9012`, `XXXXX1234X`, `support@banka.example`).

## Limitations

- **Synthetic text** is cleaner and more explicit than real complaints; real urgent posts in particular rarely state
  their timing the way these scenarios do.
- **LLM labels**, not human labels.
- **Language balance** favours Hinglish, English and Hindi.
- **Placeholders** such as `Bank B` are not how real people write; a model trained on this data may need real brand
  names in its fine-tuning data to handle them.
- Category lists and turnaround times are as of 2026. Not legal advice.
- The texts are fictional. Any resemblance of a placeholder to a real company is unintended.

## Licence and citation

Apache-2.0. Copyright 2026 Arun Prabhakaran. An independent personal release. The texts were generated with Gemma 4
and Qwen3.6, both released under Apache-2.0.

```bibtex
@misc{prabhakaran2026nandidata,
  author = {Arun Prabhakaran},
  title  = {Nandi synthetic complaints: labelled complaints in Indian languages and Hinglish},
  year   = {2026},
  url    = {https://huggingface.co/datasets/LatentAILabs/nandi-grievance-synthetic}
}
```

## More from the author

Built by **Arun Prabhakaran** (Latent AI Labs). Open models and datasets for Indian languages.

- Model trained on this data: [Nandi](https://huggingface.co/LatentAILabs/nandi-grievance-indic)
- Summary and FAQ: [Nandi: Open-Source Complaint Routing for Indian Languages](https://latentailabs.github.io/nandi-grievance-routing/)
- Articles and FAQs: [latentailabs.github.io](https://latentailabs.github.io/)
- Medium: [@arunp0](https://medium.com/@arunp0)
- YouTube: [@LatentAILabs](https://www.youtube.com/@LatentAILabs) — how AI works, measured on real GPUs
- GitHub: [arunp0](https://github.com/arunp0) · LinkedIn: [arunp0](https://www.linkedin.com/in/arunp0/)
