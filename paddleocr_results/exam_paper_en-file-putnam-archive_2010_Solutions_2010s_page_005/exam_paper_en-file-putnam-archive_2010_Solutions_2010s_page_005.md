B–5 First solution. The answer is no. Suppose otherwise.For the condition to make sense, f must be differentiable. Since  is strictly increasing, we must have $f^{\prime}(x)\geq0$ for all x. Also, the function $f^{\prime}(x)$ is strictly increasing:${\mathrm{i f~}}y>x$ : then $f^{\prime}(y)=f(f(y))>f(f(x))=$ $f^{\prime}\left(x\right)$ . In particular,$f^{\prime}(y)>\overset{\cdot}{0}$ for all $y\in\mathbb{R}$ ：

For any $x_{0}\geq-1,if f(x_{0})=b and f^{\prime}(x_{0})=a>0$ ,then $f^{\prime}(x)>a\;\mathrm{f o r}\;x>x_{0}$ and thus $f(x)\geq a(x-x_0)+b$ for $x\geq x_{0}$ . Then either $b<x_{0}$ or $a=f^{\prime}(x_0)=f(f(x_0))=$ $f(b)\geq a(b-x_{0})+b$ . In the latter case,$b\leq a(x_{0}+$ $1)/(a+1)\leq x_{0}+1$ . We conclude in either case that 

$f(x_{0})\leq x_{0}+1\mathrm{~f o r~a l l~}x_{0}\geq-1$ 



It must then be the case that $f(f(x))=f^{\prime}(x)\leq1$ for all x, since otherwise $f(x)>x+1$ for large x. Now by the above reasoning, if $f(0)=b_{0}$ and $f^{\prime}(0)=$ $a_{0}>0$ ,then $f(x)>a_{0}x+b_{0}$ for $x>0$ 1. Thusfor $x>\operatorname*{m a x}\{0,-b_{0}/a_{0}\}$ ,we have $f(x)>0$ and $f(f(x))>$ $a_{0}x+b_{0}$ . But then $f(f(x))>1$ for sufficiently large ,a contradiction.



Second solution. (Communicated by Catalin Zara.)Suppose such a function exists. Since f is strictly increasing and differentiable, so is $f\circ f=f^{\prime}$ In particular, f is twice differentiable; also,$f^{\prime\prime}(x)=$ $f^{\prime}\left(f\left(x\right)\right)f^{\prime}\left(x\right)$ is the product of two strictly increasing nonnegative functions, so it is also strictly increasing and nonnegative. In particular, we can choose $\alpha>0$ and $M\in\mathbb{R}$ such that $f^{\prime\prime}(x)>4\alpha$ for all $x\geq M$ . Then for all $x\geq M$ ,

$$f(x)\geq f(M)+f'(M)(x-M)+2\alpha(x-M)^2.$$

In particular, for some $M^{\prime}{>}M$ ,we have $f(x)\geq\alpha x^{2}$ for all $x\geq M^{\prime}$ 



Pick $T>0$ so that $\alpha T^{2}>M^{\prime}$ . Then for $x\geq T,f(x)>$ $M^{\prime}$ and so $f^{\prime}(x)=f(f(x))\geq\alpha f(x)^{2}$ .Now 

$$\frac{1}{f(T)}-\frac{1}{f(2T)}=\int_{T}^{2T}\frac{f'(t)}{f(t)^2}dt\geq\int_{T}^{2T}\alpha dt;$$

however, as $T\rightarrow\infty.$ , the left side of this inequality tends to O while the right side tends ${\mathrm{t o}}+\infty.$ ,a contradiction.

Third solution. (Communicated by Noam Elkies.)Since f is srictly increasing, for some yo, we can define the inverse function $g(y)$ of $f$ for $y\geq y_{0}$ . Then $x=g(f(x))$ , and we may differentiate to find that $1=g^{\prime}(f(x))f^{\prime}(x)=g^{\prime}(f(x))f(f(x))$ 1. It follows that $g^{\prime}(y)=1/f(y)\;\mathrm{f o r}\;y\geq y_{0};$ ; since g takes arbitrarily large values, the integral $\scriptstyle\int_{y_{0}}^{\infty}d y/f(y)$ must diverge. One then gets a contradiction from any reasonable lower bound on $f(y)$ for y large,$\mathrm{e.g}$ ., the bound $f(x)\geq\alpha x^{2}$ from the second solution. (One can also start with a linear lower bound $f(x)\geq\beta x$ , then use the integral expression for g to deduce that $g(x)\leq\gamma\log x$ , which in turn forces $f(x)$ 1to grow exponentially.)



B-6 For any polynomial $p(x)$ ,let $[p(x)]A$ . denote the $n\times n$ matrix obtained by replacing each entry $A_{i j}$ of Aby $p(A_{i j})$ ;thus $A^{[k]}=[x^{k}]A$ Let $P(x)=x^{n}+a_{n-1}x^{n-1}+$ $\cdots+a_{0}$ denote the characteristic polynomial of A. By the Cayley-Hamilton theorem,

$$\begin{align*}0=&A\cdot P(A)\\=&A^{n+1}+a_{n-1}A^n+\cdots+a_0A\\=&A^{[n+1]}+a_{n-1}A^{[n]}+\cdots+a_0A^{[1]}\\=&[xp(x)]A.\end{align*}$$

Thus each entry of A is a root of the polynomial $x p(x)$ Now suppose $m\geq n+1$ . Then 

$$\begin{align*}0=[x^{m+1-n}P(x)]A\quad\\=A^{[m+1]}+a_{n-1}A^{[m]}+\cdots+a_0A^{[m+1-n]}\end{align*}$$

since each entry of A is a root of $x^{m+1-n}P(x)$ 、). On the other hand,

$$\begin{align*}0=&A^{m+1-n}\cdot P(A)\\=&A^{m+1}+a_{n-1}A^m+\cdots+a_0A^{m+1-n}.\end{align*}$$

Therefore if $A^{k}=A^{[k]}\mathrm{~f o r~}m+1-n\leq k\leq m,$ ,then $A^{m+1}{=}A^{[m+1]}$ 1. The desired result follows by induction on m.



Remark. David Feldman points out that the result is best possible in the following sense: there exist examplesof $n\times n$ matrices A for which $A^{k}=A^{[k]}$ for 

$k=1,\ldots,n\mathrm{b u t}A^{n+1}\neq A^{[n+1]}$ 

