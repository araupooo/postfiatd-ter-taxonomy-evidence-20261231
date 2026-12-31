# postfiatd transaction result-code taxonomy evidence

Pinned upstream commit: 0085a1ff885d6a446369cf73a4430f75af22be55

harness.py is a stdlib-only synthetic model. It does not execute postfiatd.

## Claims

- Classes and ranges: tel -399..-300, tem -299..-200, tef -199..-100, ter -99..-1, tes 0, tec 100..255 (include/xrpl/protocol/TER.h, enum TER and class predicates isTel/isTem/isTef/isTer/isTes/isTec). Literal upstream excerpt: `telLOCAL_ERROR = -399,` Case tel-low, expected tel.
- Representative codes: telLOCAL_ERROR -399, temMALFORMED -299, tefFAILURE -199, terRETRY -99, tesSUCCESS 0, tecCLAIM 100 (include/xrpl/protocol/TER.h). Case code-tes, expected 0.
- Boundaries (model): tel/tem/tef span 100 values each, ter spans 99 values (-99..-1); 1..99 is unclassified; below -399 unclassified. Cases range-widths, gap-1-99, below-tel.
- Predicate note: isTec is open-ended above 100 in the predicate, while the documented tec range ends at 255; the model records both. Cases tec-high (255) and tec-predicate-open (True at 300).

## Scope limits

Model-only claims are labeled model. Individual code meanings beyond class membership are out of scope.
