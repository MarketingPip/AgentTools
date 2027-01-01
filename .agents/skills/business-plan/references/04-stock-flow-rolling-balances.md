# 4. Stock-flow (rolling balances)

> Section 4 of the Layerz modeling guide, version 1.5.0, copied verbatim by `scripts/build-plugin-skills.ts`. The formula language is `formula-spec://reference` (inline: `layerz_get_conventions { include_formula_spec: true }`).

Cash, ARR, retained earnings, debt, fixed assets:

1. create a `balance` with `opening_balance`;
2. for each flow, a `formula` whose value is the per-period delta (outflows
   negative);
3. attach each flow as a `callup` child of the balance (`source: <flow>`);
4. when a flow depends on the balance itself (interest on debt, churn on ARR),
   read the previous period with the lag suffix `_M-1` / `_Q-1` / `_Y-1` on
   the balance to break the cycle.

A balance without callup children stays flat at `opening_balance` forever:
almost always a modeling bug. The balance rolls at the finest grain of the
horizon whatever its declared `timeline_ref`; a balance declared on a window
(`weekly`, or a calendar grain with `window: true`) rolls there.

### Week-by-week cash (a 13-week forecast)

The weekly window is a short run of weeks (Monday to Sunday, labels
`YYYY-Www`, 53 at most) next to the plan, never the plan's horizon by week:

1. open it with `meta` `timelines: { weekly: { start, end } }` (13 weeks
   from the Monday of the current week); the monthly plan keeps its horizon;
2. a line lives in it by declaring `timeline_ref: "weekly"`: receipts and
   payments typed week by week, and a weekly `balance` for cash, its
   `opening_balance` being the bank balance at the start of the window;
3. a weekly formula or callup reads a monthly line of the plan directly
   (`Payroll`): the month is spread over its days, so a week holds its share
   of each month it touches. A flow paid on a date sets `at` to that day on the
   monthly line (`at: 28` for payroll, 1 for rent, 31 = the last day): the
   whole month then lands in the week holding that day;
4. the plan reads a weekly line the same way (each month takes the days of
   the weeks it holds); a month the window covers in part holds that part only;
5. roll the forecast with `meta` `roll_weekly: true`: one week more at the
   end, every value following its week. The past weeks stay in the window
   (53 at most; then the oldest leaves and the weekly balance opens on its
   closing), so never move `start` by hand to roll;
6. the previous week is `_W-1` on a weekly line. A calendar lag (`_M-1`)
   has no meaning there, and `_W-1` none on a monthly line.
