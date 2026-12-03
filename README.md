# A Lower Bound of 970 for the Covering Number C(40,12,5)

This note proves $C(38,10,3)\ge82$. Two applications of the point-link bound then give $C(39,11,4)\ge291$ and $C(40,12,5)\ge970$. Here $C(v,k,t)$ is the smallest number of $k$-element blocks on $v$ points that cover every $t$-element subset.

The [v1.0.0 release](https://github.com/convarianceco-create/covering-design-lower-bound-970/releases/tag/v1.0.0) contains the English paper and its supplementary archive. The argument rules out a hypothetical 81-block triple covering using the [21-block local classification](classification.md) from the preceding [960-bound manuscript](https://cairn-commons.com/claims/C-94), together with counts for blocks containing exceptional points.

As a separate check of the final block-count exclusion, run the following with Python 3.10 or later and compare with [count-output.txt](count-output.txt). The script starts from the inequalities proved in the paper.

~~~sh
python -B count.py
~~~

To compile the paper, run the following command twice from the supplementary archive. The archive also contains the local classification proof, checking script, and expected output.

~~~sh
pdflatex covering-design-lower-bound-970.tex
~~~

OpenAI Codex contributed to proof development, manuscript preparation, and verification.
