(by elementary algebra, or Cramer's rule), so the center of the circle is rational. This proves the desired result.

Remark: The above solution is deliberately more verbose than is really necessary. A shorter way to say this is that any two distinct rational points determine a rational line (a line of the form $ax+by+c=0\;with a,b,c$ rational), while any two nonparallel rational lines intersect at a rational point. A similar statement holds with the rational numbers replaced by any field.

Remark: A more explicit argument is to show that the equation of the circle through the rational points $(x_{1},y_{1}),(x_{2},y_{2}),(x_{3},y_{3})$ is 



$$0=\det\begin{pmatrix}x_{1}^{2}+y_{1}^{2}\quad x_{1}\quad y_{1}\quad1\\x_{2}^{2}+y_{2}^{2}\quad x_{2}\quad y_{2}\quad1\\x_{3}^{2}+y_{3}^{2}\quad x_{3}\quad y_{3}\quad1\\x^{2}+y_{3}^{2}\quad x\quad y\quad1\end{pmatrix}$$

which has the form $a(x^{2}+y^{2})+d x+e y+f=0$ for $a,d,e,f$ rational. The center of this circle is $(-d/(2a),-e/(2a))$ , which is again a rational point.

B-2 We claim that $F_{n}(x)=(\ln x-a_{n})x^{n}/n!$ ,where $a_{n}=$ $\textstyle\sum_{k=1}^{n}1/k$ . Indeed, temporarily write $G_{n}(x)=(\ln x-$ $a_{n})x^{n}/n!{\mathrm{~f o r~}}x>0$ and $n\geq1;$ ;then limx $\scriptstyle\to0G_{n}(x)\;=\;0$ and $\dot{G}'_{n}(x)=(\ln x-a_{n}+1/n)x^{n-1}/(n-1)!=\dot{G}'_{n-1}(x)$ and the claim follows by the Fundamental Theorem of Calculus and induction on n.



Given the claim, we have $F_{n}(1)=-a_{n}/n!$ and so we need to evaluate $-\lim_{n\to\infty}\frac{a_n}{\ln n}$ . But since the function $1/x$ is strictly decreasing for x positive,$\sum_{k=2}^{n}1/k=a_{n}-$ 1 is bounded below by $\int_{2}^{n}dx/x=\ln n-\ln2$ and above by $\int_{1}^{n}dx/x=\ln n$ .It follows that lin $\begin{array}{r}{\mathrm{n}_{n\rightarrow\infty}\frac{a_{n}}{\ln n}=1}\end{array}$ ,and the desired limit is $-1$ 



B–3 The largest possible radius is $\frac{\sqrt{2}}{2}$ . It will be convenient to solve the problem for a hypercube of side length 2instead, in which case we are trying to show that the largest radius is $\sqrt{2}$ 



Choose coordinates so that the interior of the hypercube is the set $H=[-1,1]^{4}$ in $\mathbb{R}^{4}$ . Let C be a circle centered at the point P. Then C is contained both in H and its reflection across $P;$ these intersect in a rectangular paralellepiped each of whose pairs of opposite faces are at most 2 unit apart. Consequently, if we translate C so that its center moves to the point $O=(0,0,0,0)$ at the center of H, then it remains entirely inside H .

This means that the answer we seek equals the largest possible radius of a circle C contained in H and centered at O. Let $v_{1}=(v_{11},\ldots,v_{14})$ and $v_{2}\;=$ $\left(v_{21},\ldots,v_{24}\right)$ be two points on C lying on radii perpendicular to each other. Then the points of the circle can be expressed as $v_{1}\cos\theta+v_{2}\sin\theta\;\mathrm{f o r}\;0\leq\theta<2\pi$ . Then C lies in H if and only if for each i, we have 

$$\left|v_{1i}\cos\theta+v_{2i}\sin\theta\right|\leq1\qquad(0\leq\theta<2\pi).$$

In geometric terms, the vector $\left(v_{1i},v_{2i}\right)$ in $\mathbb{R}^{2}$ has dot product at most 1 with every unit vector. Since this holds for the unit vector in the same direction as $(v_{1i},v_{2i})$ ,we must have 



$$v_{1i}^{2}+v_{2i}^{2}\leq1\qquad(i=1,\ldots,4).$$

Conversely, if this holds, then the Cauchy-Schwarz inequality and the above analysis imply that C lies in H.If r is the radius of C, then 



$$\begin{aligned}2r^{2}&=\sum_{i=1}^{4}v_{1i}^{2}+\sum_{i=1}^{4}v_{2i}^{2}\\&=\sum_{i=1}^{4}(v_{1i}^{2}+v_{2i}^{2})\\&\leq4,\end{aligned}$$

so $r\leq{\sqrt{2}}$ . Since this is achieved by the circle through $(1,1,0,0)$ and $(0,0,1,1)$ ,it is the desired maximum.

Remark: One may similarly ask for the radius of the largest -dimensional ball inside an n-dimensional unit hypercube; the given problem is the case $(n,k)=(4,2)$ Daniel Kane gives the following argument to show that the maximum radius in this case is ${\frac{1}{2}}{\sqrt{\frac{n}{k}}}$ . (Thanks for Noam Elkies for passing this along.)



We again scale up by a factor of $^2,$ so that we are trying to show that the maximum radius r of a k-dimensional ball contained in the hypercube $[-1,1]^{n}\;\mathrm{i s}\;{\sqrt{\frac{n}{k}}}$ . Again,there is no loss of generality in centering the ball at the origin. Let $T:\mathbb{R}^{\bar{k}}\to\mathbb{R}^{n}$ be a similitude carrying the unit ball to this embedded k-ball. Then there exists a vector $v_{i}\in\mathbb{R}^{k}$ such that for $e_{1},\ldots,e_{n}$ :the standard basis of $\mathbb{R}^{n},x\cdot v_{i}=T(x)\cdot e_{i}$ for all $x\in\mathbb{R}^{k}$ . The condition of the problem is equivalent to requiring $|v_{i}|\leq1$ for all i,while the radius r of the embedded ball is determined by the fact that for all $x\in\mathbb{R}^{k}$ 



$$r^{2}\left(x\cdot x\right)=T\left(x\right)\cdot T\left(x\right)=\sum_{i=1}^{n}x\cdot v_{i}.$$

Let M be the matrix with columns $v_{1},\ldots,v_{k};$ ;then $M M^{T}=r^{2}I_{k}$ , for $I_{k}$ the $k\times k$ : identity matrix. We then have 



$$\begin{aligned}kr^{2}&=\mathrm{Trace}\big(r^{2}I_{k}\big)=\mathrm{Trace}\big(MM^{T}\big)\\&=\mathrm{Trace}\big(M^{T}M\big)=\sum_{i=1}^{n}|v_{i}|^{2}\\&\leq n,\end{aligned}$$

yielding the upper bound $r\leq{\sqrt{\frac{n}{k}}}$ 

To show that this bound is optimal, it is enough to show that one can find an orthogonal projection of $\mathbb{R}^{n}$ onto $\mathbb{R}^{k}$ so that the projections of the $e_{i}$ all have the same norm (one can then rescale to get the desired configuration of $v_{1},\ldots,v_{n})$ . We construct such a configuration by a "smoothing" argument. Startw with any projection. Let 