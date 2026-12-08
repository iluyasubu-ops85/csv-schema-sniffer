# csv-schema-sniffer

Fast zero-dependency CSV column type and nullability sniffer for automated data pipelines.

## Overview

`csv-schema-sniffer` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `csv_sniffer.py` into your project or install directly from source:

```bash
git clone https://github.com/iluyasubu-ops85/csv-schema-sniffer.git
cd csv-schema-sniffer
python -m py_compile csv_sniffer.py
```

Import `csv_sniffer` in Python:

```python
import csv_sniffer
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
