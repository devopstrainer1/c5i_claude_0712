# Approved components (reuse before create)
All live in components/. All styling comes from design-system/tokens.json.

| Function | Signature | Use |
| --- | --- | --- |
| status_badge | status_badge(label: str, kind: "success"|"warning"|"danger"|"neutral") | Status. Always shows the text label; never color alone. |
| metric_card | metric_card(title: str, value: str, help_text: str = "") | One headline number. |
| error_banner | error_banner(message: str) | Plain-language failure. Never pass exception text or URLs. |
| empty_state | empty_state(title: str, hint: str) | Nothing to show; say why and what to do next. |
| loading | with loading("Finding similar claims"): ... | Spinner with a label. |

Missing component? Stop and propose it (signature + usage example) before writing code.
Example:
    status_badge("Approved", "success")
    metric_card("Premium", "$1,240", "per year")
