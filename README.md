# Roman Urdu Toolkit

[![CI](https://github.com/mfarhan077/roman-urdu-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/mfarhan077/roman-urdu-toolkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

**Understand Roman Urdu chat messages with a tiny, dependency-free Python library.**

More than 200 million people in Pakistan and India type Urdu in Latin script every day — on WhatsApp, in SMS, in comments. A patient writes *"kal shaam 7 baje appointment chahiye"* and a clinic's chatbot has to understand: booking intent, tomorrow, 7 PM. Existing Roman Urdu resources are mostly datasets and heavy ML models. This toolkit is the opposite: small, fast, standard-library-only rules that you can drop into any chatbot or backend today.

## Live demo

Try it in the browser — the demo runs this exact library code on the server:
**[roman-urdu-toolkit.vercel.app](https://roman-urdu-toolkit.vercel.app)**
(`POST /api/parse` with `{"text": "..."}`). Source in [`web-demo/`](web-demo/).

## Features

- **Spelling-variant normalization** — `chahye`, `chaiye`, `chahiye` all become one canonical form; same for `bajay`/`baje`, `subha`/`subah`, `sham`/`shaam`, and more.
- **Intent detection** — booking, cancellation, reschedule, price inquiry, greeting, thanks.
- **Date/time extraction** — relative days (`aaj`, `kal`, `parson`, `agle hafte`), parts of day (`subah`, `dopahar`, `shaam`, `raat`), and clock times with digits or Urdu number words (`7 baje`, `saade teen baje` = 3:30, `dhai baje` = 2:30).
- **Urdu number-word parsing** — `ek`, `do`, `teen`, `das`, `bees`, `pachaas`, and compounds like `do sau` (200) or `ek hazaar do sau` (1200).
- **Zero dependencies** — Python 3.10+ standard library only.

## Install

```bash
pip install git+https://github.com/mfarhan077/roman-urdu-toolkit.git
```

## Quickstart

```python
from roman_urdu import parse_message

result = parse_message("Assalam o Alaikum, kal shaam 7 bajay appointment chaiye")
print(result.intent)      # 'booking'
print(result.normalized)  # 'assalamualaikum kal shaam 7 baje appointment chahiye'
print(result.datetime)    # tomorrow at 19:00
print(result.to_dict())   # JSON-friendly dict
```

To try the same parser from your terminal, pass a quoted example message:

```bash
python -m roman_urdu "kal shaam 7 baje appointment chahiye"
```

The command prints the booking intent, normalized text, an ISO datetime
for tomorrow at 19:00 (relative to your local date), and the numbers `[7]`.
If no datetime is found, it prints `datetime: None`. Use
`python -m roman_urdu --help` for usage. The command only parses text
locally; it does not send a message or make an appointment.

Individual building blocks are importable too:

```python
from roman_urdu import normalize, detect_intent, extract_datetime, parse_number_words

normalize("fees kitnay hain?")            # 'fees kitne hain'
detect_intent("meri appointment cancel kar dein")  # 'cancellation'
extract_datetime("parson subah 9 baje")   # day after tomorrow, 09:00
parse_number_words("paanch sau rupay")    # 500
```

## Use cases

- WhatsApp appointment/chatbot systems for clinics, salons, and local businesses in Pakistan
- Customer-support triage for Roman Urdu messages
- Any backend that receives free-text Roman Urdu and needs structured intent + datetime

## Roadmap

- Saraiki and Punjabi (Roman script) variants
- More intents: location inquiry, doctor availability, follow-up
- Duration parsing (`aadha ghanta`, `do ghante baad`)
- Optional ML intent classifier trained on community-contributed examples
- JavaScript/TypeScript port

## Contributing

Contributions are very welcome — especially from people who speak Urdu, Saraiki, or Punjabi and know how people actually type. Every region spells differently, and that local knowledge is exactly what this project needs.

- Pick an open issue, ideally one labelled [`good first issue`](https://github.com/mfarhan077/roman-urdu-toolkit/labels/good%20first%20issue), and comment on it so others know you are on it.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for setup and test instructions.
- Add tests for every new phrase, variant, or intent.

If this toolkit helps your chatbot or your own Roman Urdu project, consider giving it a ⭐ on GitHub — it helps other developers in Pakistan and India discover it.

## License

[MIT](LICENSE)
