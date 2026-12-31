# Claim index

Pinned upstream commit: 0085a1ff885d6a446369cf73a4430f75af22be55

| Claim | Case | Expected | Source |
| --- | --- | --- | --- |
| tel low boundary -399 | tel-low | tel | include/xrpl/protocol/TER.h |
| tem low boundary -299 | tem-low | tem | include/xrpl/protocol/TER.h |
| tef low boundary -199 | tef-low | tef | include/xrpl/protocol/TER.h |
| ter low boundary -99 | ter-low | ter | include/xrpl/protocol/TER.h |
| tes is zero | tes-zero | tes | include/xrpl/protocol/TER.h |
| tec low boundary 100 | tec-low | tec | include/xrpl/protocol/TER.h |
| values 1 to 99 unclassified | gap-1-99 | none | model |
| negative class widths 100 100 100 99 | range-widths | [100, 100, 100, 99] | model |
