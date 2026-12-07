# Translation Estimate Calculator

A small command-line utility for estimating English-to-Japanese translation fees and turnaround from source word count.

**Live service:** [Ryu Language Studio](https://rlstudio.ai.studio/)

## What it does

- Counts English source words from a UTF-8 text file or standard input
- Estimates the fee from a configurable per-word rate
- Applies a configurable minimum fee
- Estimates turnaround from a configurable daily capacity
- Prints a plain-text or JSON estimate summary
- Runs locally without uploading or storing source text

## Defaults

The initial values reflect Ryu Language Studio's published starting terms:

- English to Japanese: **USD 0.05 per source word**
- Minimum fee: **USD 25**
- Capacity: **2,000 source words per business day**

Final quotes may vary by subject matter, terminology, formatting, research, and schedule.

## Run locally

Python 3.10 or later is required. No third-party dependencies are needed.

Estimate a text file:

```bash
python3 estimate.py source.txt
```

Or pipe text through standard input:

```bash
cat source.txt | python3 estimate.py --json
```

Run the tests:

```bash
python3 -m unittest
```

## 日本語概要

英文テキストファイルから、英日翻訳の概算料金と納期目安を計算する小さなコマンドラインツールです。本文はローカルでのみ処理され、サーバーへ送信されません。

初期値は、Ryu Language Studioの公開料金に基づいています。

- 英日翻訳：1ワードあたり0.05米ドルから
- 最低料金：25米ドル
- 対応目安：1営業日あたり2,000ワードまで

## Roadmap

- Browser-based interface
- Japanese source-character counting for Japanese-to-English estimates
- Optional rush-delivery and proofreading settings
- Downloadable estimate summary
- English and Japanese interface toggle

## Privacy

The calculator runs entirely on the local machine. It does not send source text to a server or store project content.

## License

MIT
