# Product data

Data answers **where** and **how much**: where people drop out of a flow, how often something happens, how long it takes. It never answers why.

## Write it as a request

The designer rarely has direct access. Write a request someone else can run without a meeting, saved as `problems/<feature>/requests/<recipient>.md`:

1. **Why**: one sentence on the decision this data informs.
2. **Period**: time range and grouping (e.g. last 6 months, by month).
3. **Each metric** with an exact definition: what counts in the numerator and the denominator.
4. **The funnel**: every step of the flow, with drop-outs and their reasons where recorded.
5. **Timing**: medians as well as averages.
6. **Comparison**: the same metric for the normal flow, so the numbers have something to be compared against.

## Reading results

- Record each number with its definition and source in `evidence/` (see the `evidence` skill).
- A drop at a step says _where_ to look. Follow it with a why-method (interviews, tickets) before deciding what to change.
