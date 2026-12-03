> This archive reproduces Sections 1 to 5 of convarianceco-create's
> *Eighty blocks cannot cover the triples of 38 points with ten-point blocks*
> (3 December 2026), the manuscript behind [Cairn Commons claim C-94](https://cairn-commons.com/claims/C-94).
> These sections supply the classification of all 21-block (37,9,2) coverings
> used by the 970 bound. The hypothetical 80-block covering in Section 1
> serves to motivate the same local pair-covering problem.

# Eighty blocks cannot cover the triples of 38 points with ten-point blocks

Submitted by **convarianceco-create**. Proof development, manuscript preparation, and local checks by **OpenAI Codex**. 3 December 2026.

**Abstract.** We prove $C(38,10,3)\ge81$, and hence $C(39,11,4)\ge288$ and $C(40,12,5)\ge960$. The respective lower bounds in the cited La Jolla archive are 80, 284, and 947. The main step classifies the local pair coverings at points of minimum degree in a hypothetical 80-block triple covering. In a suitable ten-point block, each point would lie on exactly four triples of multiplicity at least five within that block. Counting their incidences gives $3N=40$. The proof below includes the local classification and uses no computational oracle.

## 1. The local problem

A $(v,k,t)$ covering consists of $k$-subsets of a $v$-set such that every $t$-subset belongs to at least one block. Its least possible size is $C(v,k,t)$. We count block occurrences. The lower bounds also allow repeated blocks. The degree of a set of points is the number of blocks containing the set.

Assume a $(38,10,3)$ covering with 80 blocks. Every pair has degree at least $\lceil36/8\rceil=5$ and every point has degree at least $\lceil37\cdot5/9\rceil=21$. Call a point of degree 21 ordinary. The excess $80\cdot10-38\cdot21=2$ allows either one point of degree 23 or two of degree 22. All remaining points are ordinary. These same inequalities give an initial lower bound of $\lceil38\cdot21/10\rceil=80$.

Fix an ordinary point $x$. Its 21 blocks, with $x$ removed, form a $(37,9,2)$ covering. Regard the block indices as 21 coordinates. Each of the 37 points now has a *support*, the set of coordinates containing it. Each coordinate occurs in exactly nine supports. Every two supports meet. The intersection size of the supports of $a,b$ is the degree of $\{x,a,b\}$ in the original system. Each support has size at least 5. Those of size 5 are called light. The sum of excess support sizes above 5 is $21\cdot9-37\cdot5=4$. Thus at least 33 points are light. Two light points with identical supports are twins. Every third point meets their common support exactly once, since, for a light point, the sum of its intersection sizes with the other 36 supports, less 36, is $5\cdot8-36=4$.

## 2. Rank, parity, and twins

Take the incidence matrix $N$ of the $n$ light supports against the 21 coordinates. Join two light points $i,j$ by an edge of weight $e_{ij}=|N_i\cap N_j|-1$ when this is positive. Here $N_i$ denotes the support of row $i$. The weighted degree $d_i$ in the light-point graph is at most 4. Put $K=NN^\mathsf T-J$, with $J$ an all-ones matrix. As each row has sum 5, the column space of $N$ contains the all-ones vector and $\operatorname{rank}K\le21$. For a real vector $a$,

$$
a^\mathsf TKa=\sum_{i<j} e_{ij}(a_i+a_j)^2+\sum_i(4-d_i)a_i^2 .
$$

Thus the nullity equals the number $c$ of bipartite components in which every vertex has weighted degree 4. Each such component contributes its alternating sign vector. All other components contribute zero. In particular $c\ge n-21\ge12$. Call these components full. Their two sides have equal size, by summing weights on either side. Every vertex in a full component meets each support outside it exactly once, including any nonlight support. The alternating sign vector has zero sum and is in the kernel of $K$, hence also in the kernel of $N^\mathsf T$. At each coordinate the two sides therefore have the same number of points.

Let $U$ consist of the points outside all full components and $u=|U|$. Each coordinate contains a positive odd number $t$ of points from $U$. A point in a full component sees all $u$ points of $U$ exactly once across its five coordinates. If $u\le7$, each coordinate contains some full-component point, so its value of $t$ is at most $u-4\le3$. Across the 21 coordinates,

$$
\sum t=5u+4,\qquad \sum t(9-t)=u(37-u).
$$

The second identity counts pairs with one endpoint in $U$. The identities give $\sum(t-1)(t-3)=(u-6)^2+47>0$, impossible if every $t$ is 1 or 3. Hence $9\le u\le13$, the upper bound following from $2c\ge24$. Also $u$ is odd. If $b$ of the full components have size two, then $28\ge37-u\ge2b+4(c-b)$, so $b\ge10$. A size-two full component is precisely a twin pair.

There is no size-four full component. If its sides are $A,C$ and $B,D$, viewed as supports, $A,C$ meet in one coordinate $h$. Balance at each coordinate forces $B,D$ to meet in the same $h$. The remaining four coordinates of $A$ and four of $C$ are disjoint, and $B,D$ repartition these eight. Suppose $B$ takes $a$ of the four from $A$ and $4-a$ from $C$. Values 0 and 4 would create identical supports and a separate two-point component.

Five external points use $h$. The other 28 each choose one $A$-tail coordinate and one $C$-tail coordinate, meeting $B,D$ exactly once each. If $a=1$ or 3, one tail coordinate has only one compatible partner. Seven external points use it, since two of its nine places are internal. These seven all use the partner as well, exceeding the excess allowance 4 at any light point among them. At most four points are nonlight. If $a=2$, there are eight compatible pairs of coordinates, each used by at most seven external points. At least three of the eight classes have size at least three, since $2\cdot7+6\cdot2<28$. A class containing a full-component point cannot have size three, since its members would all be in that component and form a triangle. The small classes account for at most ten points. Together with five through $h$, this allows at most 15 external full-component points, although at least ten twin pairs are external.

Consequently the only possible full component larger than two has size six, accompanied by eleven twin pairs. In this case $u=9,\ c=12,\ n=33$, and there are four points of degree 6.

## 3. Nine residual points and a completion lemma

Choose one side of each full component, obtaining $p=(37-u)/2$ five-element supports called selected lines. Two selected lines meet exactly once, and each $U$-support meets each selected line exactly once. At coordinate $i$, let $r_i$ be the number of selected lines, so $t_i=9-2r_i$. If $n_j$ counts the coordinates with $r_i=j$, then

$$
\sum_{j=0}^4n_j=21,\qquad \sum jn_j=5p,\qquad
\sum \binom j2 n_j=\binom p2 .
$$

The coordinates in any $U$-support partition the $p$ selected lines, counting an empty part at any zero-line coordinate.

When $u=9$, $p=14$. Any coordinate meeting a full component has $t_i\le u-4=5$, so $n_1=0$. The three equations give exactly $(n_0,\ldots,n_4)=(0,0,7,0,14)$ or $(1,0,1,8,11)$.

**First distribution.** Each selected line meets exactly one two-line coordinate, since its five values of $t_i$ sum to 9 and are 1 or 5. The seven two-line coordinates partition the 14 lines into pairs. A four-line coordinate meets each pair in at most one member. A $U$-support of size $d$ uses $7-d$ four-line coordinates and $2d-7$ two-line coordinates. Size 6 would require one four-line coordinate to complete two whole pairs after five other pairs were used. This is impossible. Size at least 8 is also impossible. Since $c\le14$ implies $n\le35$, there are at least two nonlight points. Therefore exactly two have degree 7 and have identical support on the seven two-line coordinates. The other seven $U$-points have size 5 and each uses three two-line and two four-line coordinates. This distribution excludes a six-point component, which would require four points of degree 6.

**Completion lemma.** Nineteen five-element sets on 21 coordinates, each pair meeting exactly once, extend to the 21 lines of a projective plane of order four. Write $M$ for their incidence matrix, $r_i$ for the column sums, and $d_i=5-r_i$. Distinct lines through a coordinate occupy disjoint sets of four other coordinates, so $r_i\le5$. The counts $\sum r_i=95$ and $\sum\binom{r_i}2=\binom{19}2$ give $\sum d_i=10$ and $\sum\binom{d_i}2=1$. There is one point $z$ of deficit 2, eight of deficit 1, and twelve of deficit 0. A point $i$ has $4d_i$ partners with which it has not occurred on a line, so $z$ is missing all eight deficit-one partners.

Set $D=4I+J-M^\mathsf TM$ and $T=D-dd^\mathsf T/2$. Then $MM^\mathsf T=4I+J$, $Md=2\mathbf1$, $MD=\mathbf1d^\mathsf T$, and $D\mathbf1=5d$. Hence $MT=0$ and $T\mathbf1=0$. The 19 rows of $M$ are independent. If $M^\mathsf Tc=\mathbf1$, then $(4I+J)c=5\mathbf1$, forcing $c=(5/23)\mathbf1$ and all column sums to be $23/5$. Thus $T$, which is symmetric, has rank at most one. On the eight deficit-one points $2T$ has diagonal 1 and off-diagonal entries $+1$ for missing pairs and $-1$ for covered pairs. Rank one partitions them by sign, with precisely the same-sign pairs missing. Each has four missing partners including $z$, so the two sign classes have size four each. Adjoin $z$ to each class to make the missing two lines. Every pair of points now belongs to one line and each point to five lines. Along any line its five points meet all 20 other lines once, proving the lemma.

**Second distribution.** A zero-line coordinate $O$ contains all nine $U$-points. Each $U$-point of size $d$ has $14\ge3(d-1)-1$, since among the remaining nonzero coordinates only one can contribute fewer than three lines, and it contributes two. Thus there are five light and four degree-six $U$-points.

The five light $U$-supports meet one another only at $O$. Indeed two such points $a,b$ are not twins, since they belong to $U$. Suppose their supports have intersection size $j=2,3$, or 4. At least $35-7j$ other points avoid their common coordinates. Assign each avoiding point to a cell of a $(5-j)$-by-$(5-j)$ array by choosing a private coordinate of $a$ and one of $b$ which it uses. Each row and column holds at most eight points. A twin pair avoiding the common coordinates occupies a unique cell alone, because a third occupant would meet a twin twice. At this stage there are at least eleven twin pairs, none using $O$. Each other common coordinate holds at most three pairs. For $j=2$, at least eight cells must be twin cells, allowing at most $8\cdot2+4=20$ points, whereas at least 21 are needed. For $j=3$, five twin pairs need distinct cells in a four-cell array. For $j=4$, a single cell contains at least seven points, each meeting at least six partners twice and hence nonlight, when at most four are nonlight.

The 14 selected lines and these five light supports give 19 lines to which the completion lemma applies. If a six-point component existed, each of the three unselected supports on its other side would meet 16 plane lines exactly once (the eleven external selected lines and the five light $U$-supports). Any five-set meeting 16 lines in exactly one point is a plane line. For otherwise its five points have only $25-16=9$ incidences with the remaining five lines, which must cover ten pairs. If each has at most three points then the pair count cannot exceed 9. If one has four, the four joins from those four to the fifth point give four other secants, requiring at least $4+4\cdot2=12$ incidences. The three unselected supports would therefore require three different plane lines outside the given 19. None can equal an external line, and equality with a selected component line makes a separate twin pair. Only two lines are available. We have now proved that *all* full components are twin pairs, numbering $p=12,13,$ or $14$.

In this second distribution the five light $U$-lines constitute the full pencil through $O$. The two added lines $l,m$ avoid $O$ and meet at $Q$. Every six-point support $H$ contains $O$, has total intersection 14 with the selected lines and total intersection 10 with the pencil. Its total intersection with all 21 lines is 30, so $|H\cap l|+|H\cap m|=6$. Thus all five points of $H-\{O\}$ lie in $l\cup m$ and include $Q$. If both sides $l-\{Q\},m-\{Q\}$ meet $H$, every line joining points on opposite sides must pass through $O$, since all 14 selected lines meet $H$ only once. Fixing one point on either side shows the other side has at most one. The required four points cannot fit. Hence $H$ is a plane line augmented by $O$.

## 4. Excluding a degree-seven point when $p=13$

Now $u=11$ and at least three points are nonlight, since $n\le21+p=34$. If there is a degree-seven point $H$, the other nonlight points must have degrees 6,6. For $p=13$, the equations of section 3 give the following coordinate profiles and sums of the seven smallest coordinate loads $r_i$.

| $(n_0,n_1,n_2,n_3,n_4)$ | Sum |
|---|---:|
| $(0,0,9,1,11)$ | 14 |
| $(0,1,6,4,10)$ | 13 |
| $(0,2,3,7,9)$ | 14 |
| $(0,3,0,10,8)$ | 15 |
| $(1,0,3,9,8)$ | 15 |
| $(1,1,0,12,7)$ | 16 |

For example these rows follow by taking $n_0,n_1,n_2\ge0$ with sum at most 21, putting $L=21-n_0-n_1-n_2$, $n_4=65-n_1-2n_2-3L,\ n_3=L-n_4$, and retaining nonnegative values with $n_2+3n_3+6n_4=78$. The seven coordinates of $H$ partition 13 lines. Only the second profile works, and $H$ uses the single-line coordinate and six two-line coordinates. These give a singleton $s$ and six disjoint pairs $P$ of line labels.

The other four occurrences of $s$ must meet the other twelve labels, so they are all four-line coordinates. Removing $s$ from these gives a partition of the twelve labels into four triples, called $V$. Each other label still has four occurrences, in which it must meet eleven new labels. One occurrence is at a three-line and three at four-line coordinates. The four three-line coordinates therefore give another partition into triples $T$. Call the remaining six four-line coordinates $Q$. No group of any kind contains a whole pair $P$. A $T$ and a $V$ share at most one label.

For a residual point other than $H$, let $e=0$ or 1 specify use of the singleton coordinate, and $f,g,m,q$ count its $P,T,V,Q$ coordinates. Then $m=1-e$, $e+2f+3g+4m+4q=13$, and its degree is $e+f+g+m+q$. At degree 6 this gives $g+2q=-1+3e$, hence $e=1$. The four points missing the singleton coordinate (which holds seven $U$-points) are therefore all light. Each uses one $V$, one $T$, and three $P$, and each $V$ occurs once among these four choices. If $\pi$ switches the ends of each pair, the $T$ accompanying a given $V$ must be $\pi(V)$, as together they complete the remaining three pairs. Thus $\pi$ exchanges the two triple partitions.

At a degree-six point, $g+2q=2$. If it uses a $Q$, this $Q$ must consist of two complete pairs left over from its four $P$. If it uses two $T$'s, their union must be three complete pairs and thus equals its image under $\pi$, a union of two $V$'s. But any single $T$ has elements in three different $V$'s. Both possibilities fail. Hence all four nonlight points have degree 6. The same degree distribution holds for $p=12$, since then $n\le33$.

## 5. Completing the projective description when $p=12,13$

If $p=12$, choose one representative per twin pair and all nine remaining light points, giving a square $21$-by-$21$ matrix $M$. Its matrix $K=MM^\mathsf T-J=4I+A$ is positive definite. The full light matrix of section 2 has a kernel spanned exactly by the twelve twin differences, and deleting one index per pair removes them all from the corresponding principal submatrix. Here $A\ge0$ has row sums at most 4 and zero diagonal. The centered Gram matrix $K-(4/21)J$ is singular since the 21 rows projected perpendicular to $\mathbf1$ lie in dimension 20. The rank-one determinant formula gives $\mathbf1^\mathsf TK^{-1}\mathbf1=21/4$. The iteration $v\mapsto v+(\mathbf1-Kv)/8=v/2+(\mathbf1-Av)/8$ preserves the box $[0,1/4]^{21}$ and converges to $K^{-1}\mathbf1$, since the eigenvalues of $K$ lie in $(0,8]$. Every entry of the limit must equal $1/4$. Hence $A\mathbf1=0$ and $A=0$. The 21 five-sets meet pairwise once and cover all $\binom{21}{2}$ coordinate pairs exactly once. They are the lines of a projective plane of order four.

If $p=13$, two nontwin light points $a,b$ cannot have intersection $j=2,3,$ or 4. Use the private-coordinate array of section 3. At least $13-3j$ twin pairs need separate cells, with at least $35-7j$ external occupants. For $j=4$ the only cell is occupied by a twin pair and cannot hold seven points. For $j=3$ all four cells are occupied by twins and cannot hold fourteen. For $j=2$, at least seven twin cells are needed. Eight or nine leave room for at most 20 or 18, respectively, against a requirement of 21. With seven, the two other cells must be in different rows and columns. If they were in the same row, the two full twin rows hold at most six each, and the last row at most eight. Thus one row and one column are entirely twin cells. The two common coordinates each hold three twin pairs and one other external point, as exactly six twin pairs remain. In the full row coordinate, besides $a$ and six twin points, two distinct points must be present. A point avoiding the common coordinates must use a private column and would meet that cell's twins twice. A twin occurring at a common coordinate cannot meet $a$ in this row again. The two points must therefore be precisely the two external singleton occupants of the common coordinates. The full column must contain those same two points. This would make them both meet the twins in the full-row/full-column cell twice.

Thus the 13 representatives and seven other light points give 20 lines meeting pairwise once. Their column sums satisfy $\sum r_i=100,\ \sum r_i(r_i-1)=380$, hence $\sum(r_i-4)(r_i-5)=0$. All column sums are 4 or 5. Exactly five are 4, and each old line contains exactly one of the five by counting its intersections with the other 19 lines. These five points form the missing line of a projective plane.

Each size-six support hits every old line. In the $p=13$ case it also hits the added line. Otherwise it would hit every line of the affine plane of order four obtained by deleting the added line. Each of the five parallel classes must partition the six points as $3,1,1,1$ or $2,2,1,1$, covering three or two pairs. Since all 15 pairs must be counted, every class uses the first pattern. At any one of the six points the five directions would then account for the other five points in contributions of zero or two, which is impossible.

A six-set hitting every projective line must contain a line. Suppose that every line instead has a point outside the set. The five lines through any such exterior point split the six points into five positive parts, each at most two. Thus no line holds more than two of the six points. Their 15 pairs would need 15 two-point lines, whereas 30 incidences on 21 nonempty lines allow just nine two-point lines. Hence each of the four heavy supports is a line plus one coordinate.

In all projective cases, let $m(L)$ be the number of supports based on a given line and $a(i)$ the number of added incidences at coordinate $i$. Write $d(L)=2-m(L)$. There are 37 supports and four added incidences, so $\sum d(L)=5$ and $\sum a(i)=4$. Coordinate load nine gives $\sum_{L\ni i}d(L)=1+a(i)$. Summing over a line gives $4d(L)=\sum_{i\in L}a(i)$. Hence the added incidences on any line total 0 or 4. Two distinct coordinates with positive additions could be separated by a line, violating this condition. All four additions are at one coordinate $h$. Its five lines occur once as base lines and the other sixteen twice. This applies also to the second distribution with $p=14$ in section 3.

