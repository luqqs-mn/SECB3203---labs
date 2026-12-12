# QC (Quality Control) design (skeleton)

## Problem

### Input
the program will accept three inputs

- **Length:** Integer representing the DNA sequence length
- **N count:** Integer that is representing the number of unknown nucleotides (N)
- **GC percentage:** Float representing the GC content percentage


### Output

the program produces one of three text output

- 'reject'
- 'review'
- 'pass'

### Constraints
the program will run and function under a few condition

1. If the length is less than 500, the sequence is rejected
2. If the N count is greater than 10, the sequence requires review
3. If the GC percentage is below 30 or above 70, the sequence requires review
4. Otherwise, the sequence passes QC


## Pseudocode
BEGIN classify_read

INPUT length, n_count, gc \
MIN_LEN = 500 \
IF length < MIN_LEN \
    RETURN "reject" \
ELSE if n_count > MAX_N OR gc< GC_LOW OR gc > GC_HIGH \
    RETURN "review" \
ELSE \
    RETURN "pass" 

END classify_read 

BEGIN trim_low_quality

INPUT quals, threshold = 20
SET end = length of quals
WHILE end > 0 AND quals[end - 1] < threshold
    end = end - 1
END WHILE
RETURN end

END trim_low_quality

## Flowchart


```mermaid

flowchart TD
    start((Start)) --> Input[/length, n_count, gc, MIN_LEN = 500/]
    Input --> check1{is length < MIN LENGTH?}
    check1 -- Yes --> reject[reject]
    reject --> tutup
    check1 -- No --> check2{is n_count > MAX_N OR gc < GC_LOW OR gc > GC_HIGH}
    check2 -- Yes --> Review[review] 
    Review --> tutup
    check2 -- No --> pass[Pass]
    pass --> tutup((End))

```

```mermaid
flowchart TD
    start((Start)) --> Input[/quals, threshold = 20/]
    Input --> Set[/end = length of quals/]
    Set --> while{"end > 0 AND quals[end-1] < threshold"}
    while -- Yes --> process[end = end - 1] --> while
    while -- No --> End((End))
```

## Trace

 