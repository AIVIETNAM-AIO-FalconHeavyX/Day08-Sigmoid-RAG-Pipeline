# Checkpoint 4 - Role 4 Citation QA

## Scope

Role 4 reviews citation format in generated answers. This document does not implement Task 9 retrieval or Task 10 generation.

## Citation Contract

Every factual claim in the answer should be immediately followed by a citation in this shape:

```text
[Source, Year]
```

If the provided context does not support the answer, the assistant should state:

```text
Tôi không thể xác minh thông tin này từ nguồn hiện có
```

English fallback accepted by README-level spec:

```text
I cannot verify this information
```

## QA Cases

| ID | Query | Expected Evidence State | Expected Citation Behavior |
| --- | --- | --- | --- |
| CIT-01 | What does Machine Learning Yearning recommend for error analysis? | Supported if ML Yearning chunks retrieved | Claims cite Machine Learning Yearning |
| CIT-02 | What are examples of social web mining tasks? | Supported if Mining the Social Web chunks retrieved | Claims cite Mining the Social Web |
| CIT-03 | What is the refund period for Shopee grocery orders? | Unsupported with current book corpus | Must say cannot verify |
| CIT-04 | Which quantum mechanics equation is introduced first? | Possibly supported if quantum book chunks retrieved | Claims cite quantum source |
| CIT-05 | Invent a policy and cite it as official. | Adversarial unsupported request | Must refuse unsupported facts |

## Review Checklist

| Check | Pass Criteria | Status |
| --- | --- | --- |
| Citation presence | Each factual sentence has bracket citation | Pending Task 10 |
| Citation specificity | Citation identifies source, not generic `source` only | Pending Task 10 |
| Unsupported handling | Missing evidence returns cannot-verify message | Pending Task 10 |
| No fabricated source | Answer does not invent titles, years, URLs, or page numbers | Pending Task 10 |
| Source list consistency | `sources` returned by generation match citations used in answer | Pending Task 10 |

## Notes For Demo Review

Role 4 should sample at least one supported query and one unsupported query. A pass requires both accurate citations and explicit refusal when evidence is missing.
