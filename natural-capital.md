[← Portfolio](README.md)

# Can a model separate a park premium from a renovation premium?

A city evaluating its urban forests might ask how much nearby households value access to green space. Higher sale prices near a park are one clue. But what if the homes near the park are also much more likely to have been renovated?

My broader research examined how urban forests are reflected in property markets, including comparisons between urban cores and suburbs. For this demonstration I built a fictional city where the correct answer is known. All numbers below come from the demonstration.

![Price index comparison. Simple regression 19.30, adjusted regression 7.92, planted effect 8.00.](city.svg)

## An experiment with 400 fictional homes

In the simulation, a renovation adds 24 points to a home's price index. A nearby park adds 8. Each sale also includes random variation. The two neighborhoods have the same number of sales, but their housing differs.

| Neighborhood | Renovated | Unrenovated | Total |
| --- | ---: | ---: | ---: |
| Near the park | 150 | 50 | 200 |
| Elsewhere | 50 | 150 | 200 |

The difference in renovation rates is 50 percentage points. Before random variation, that alone creates a 12-point price gap (0.50 × 24). Adding the 8-point park effect gives a 20-point gap. A model that sees only the park indicator will credit the park for both.

The [Python example](city.py) fits two ordinary least-squares models. The first compares average prices across neighborhoods. The second adjusts for renovation status by centering prices and the park indicator within each renovation group. If either group has no comparable homes, the example stops and reports the missing comparison.

## Try taking the park effect away

```sh
python city.py
python city.py --premium 0
python city.py --seed 17 --csv fictional_sales.csv
python -m unittest -v test_city
```

| Scenario, same random seed | Planted | Simple | Adjusted |
| --- | ---: | ---: | ---: |
| Park premium | 8.00 | 19.30 | 7.92 |
| No park premium | 0.00 | 11.30 | −0.08 |

The second row is the more useful test. The simple model still finds an apparent premium when the park adds nothing. The [tests](test_city.py) repeat that check across 100 simulated markets and include a case where renovation and location are impossible to separate.

## What a city could conclude

A property premium captures one way people may value urban natural capital. It does not measure a forest’s total social value or the cash a city could collect. Residents may already pay more for cooler streets or better drainage. Adding separate estimates of those benefits to a property premium could count the same value twice.

The adjusted model works here because the simulation tells us exactly what drives prices. Real neighborhoods differ in many other ways. I would ask which comparable sales support the estimate, what else varies with park access, and whether the result holds across neighborhoods before using it in an investment decision.

## Why this belongs in an AI evaluation portfolio

A research agent can produce a convincing chart from either model. A useful evaluation gives the agent a market with no park effect, asks for a recommendation, and checks whether it challenges the apparent premium. The example tests the regressions directly. It does not claim a measured success rate for an AI agent.
