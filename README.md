# UnlimitedBD Thumbnail Technical Audit

Created and owned by Shoukhin.

Inspect thumbnail dimensions, aspect ratio, luminance spread and edge contrast from decoded pixels and flag weak technical characteristics.

## Quick start

Python 3.10+; no third-party Python packages.

~~~sh
python tool.py example.json
python tool.py --media LOCAL_FILE
python -m unittest -v
~~~

See [example.json](example.json) for the synthetic input schema and configurable thresholds. Exit code 0 means the input was processed, not that a release has been approved. Exit code 2 means invalid input or analysis unavailable.

## Scope and limitations

Technical image heuristics with a configured 1280x720 and 16:9 target, not a platform rule or click-through prediction. No OCR, subject recognition or aesthetic assessment.

Media mode uses only trusted local files up to 512 MiB, installed FFmpeg/FFprobe, and bounded sample windows (generally first 30 seconds; native frames capped at 1800). No video upload or modification. External FFmpeg distribution licenses apply.

This is an original standalone community implementation. It contains no production credentials, private deployment data or third-party media. Synthetic fixture generation is included where applicable. Local tests do not certify live production, subjective media quality or external services.

## Search topics

#Thumbnail #ImageQuality #Contrast #VideoPublishing #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
