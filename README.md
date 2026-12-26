# Monte Carlo pi, and how many points you need

You've probably seen the trick where you throw random points into a square, count how many land inside the quarter circle and multiply the share by 4 to get pi. I wrote this little module mostly for the second half of that question, because I think what an interviewer really wants to hear is how many points you'd need before you could trust the answer, and most people guess far too low.

```python
from montecarlo_pi import estimate_pi, standard_error, points_needed

estimate_pi(10_000, seed=7)   # 3.1496
standard_error(10_000)        # about 0.016
points_needed(0.005)          # 414,396 points to be 95% sure you're within 0.005
```

The error only shrinks with the square root of the number of points, so if you want one more correct decimal you'll need about a hundred times as many of them. You'd get away with 4,144 points to be 95% sure of being within 0.05 of pi, but you'd need 41,439,589 to be within 0.0005, and I'd say it's worth remembering because it's the same reason pricing an option by simulation gets slow so quickly.

I've also put in a `coverage` function that repeats the whole experiment and counts how often the estimate really does land inside the target, so you can check the normal approximation yourself if you'd rather not take it on trust. The tests run with `python3 -m pytest` and they check the seeded estimates and the sample sizes, along with the hundred-times rule and the coverage coming out near 95%.

If you'd like the full explanation with pictures of the points, it's at https://academicquant.co.uk/blog-estimate-pi-random-numbers?utm_source=github&utm_medium=post&utm_campaign=github-monte-carlo-pi
