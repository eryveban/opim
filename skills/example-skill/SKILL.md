---
name: example-skill
description: Text processing and analysis utility for common document operations. Use when Codex needs to: (1) Extract and clean text from various formats, (2) Perform basic text analysis and statistics, (3) Generate text summaries or reports, (4) Convert between different text encodings or formats.
---

# Example Skill - Text Processing Utility

## Quick Start

Extract text from a file:
```bash
python3 scripts/extract_text.py /path/to/file.txt
```

Generate text statistics:
```bash
python3 scripts/text_stats.py /path/to/file.txt --output json
```

## Core Capabilities

### 1. Text Extraction
Extract clean text from various file formats while preserving structure:
- Plain text files (.txt, .md)
- Structured text (.csv, .json, .xml)
- Basic PDF text extraction

### 2. Text Analysis
Perform comprehensive text analysis:
- Word count and character statistics
- Reading level assessment
- Keyword frequency analysis
- Sentiment analysis (basic)

### 3. Text Processing
Common text processing operations:
- Encoding conversion (UTF-8, ASCII, etc.)
- Text normalization and cleaning
- Line ending standardization
- Batch text operations

### 4. Report Generation
Generate formatted reports from text analysis:
- Summary reports in markdown
- Statistical reports in JSON/CSV
- Visual text summaries

## Usage Patterns

**For single file processing:**
1. Use `extract_text.py` to get clean text
2. Use `text_stats.py` for analysis
3. Use `generate_report.py` for output

**For batch operations:**
1. Use `batch_process.py` for multiple files
2. Specify output format and directory
3. Review consolidated report

**For custom analysis:**
1. Extract text using standard utilities
2. Apply custom processing logic
3. Use report templates for consistent output

## Resources

### scripts/
Core utilities for text processing operations:

- `extract_text.py` - Main text extraction utility
- `text_stats.py` - Text analysis and statistics
- `batch_process.py` - Batch file processing
- `generate_report.py` - Report generation
- `clean_text.py` - Text normalization and cleaning

### references/
Documentation for advanced usage:

- `encoding-guide.md` - Character encoding reference
- `analysis-methods.md` - Detailed analysis options
- `report-templates.md` - Custom report templates

### assets/
Templates and example files:

- `templates/` - Report templates (markdown, JSON)
- `examples/` - Sample input/output files
- `config/` - Configuration files for common use cases
