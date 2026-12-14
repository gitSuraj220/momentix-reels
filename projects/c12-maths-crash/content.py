# Class 12 Maths Crash Course 2027 — content (all computational answers verified in verify.py)
# Each chapter: formulas [(head, body)], tricks [..], solved [dict(q, m, steps=[(text, mark)], ans)], practice [(q, ans)]
CH = []

CH.append(dict(n=1, name='Relations and Functions', unit='Unit I · 8 marks (with Ch 2)', formulas=[
 ('Types of relations (on set A)', r'Reflexive: $(a,a)\in R\;\forall a$ · Symmetric: $(a,b)\in R\Rightarrow(b,a)\in R$ · Transitive: $(a,b),(b,c)\in R\Rightarrow(a,c)\in R$'),
 ('Equivalence relation', r'Reflexive + Symmetric + Transitive. Equivalence class $[a]=\{x: (x,a)\in R\}$; classes are disjoint and cover A.'),
 ('Counting', r'If $n(A)=m,\ n(B)=n$: relations $A\to B=2^{mn}$, functions $=n^{m}$, one-one functions $={}^{n}P_{m}\ (m\le n)$'),
 ('One-one (injective)', r'$f(x_1)=f(x_2)\Rightarrow x_1=x_2$ (graph: every horizontal line cuts at most once)'),
 ('Onto (surjective)', r'Range $=$ co-domain: for every $y$ there is an $x$ with $f(x)=y$'),
 ('Bijective', r'One-one + onto. Only bijective functions have an inverse.'),
], tricks=['Relation check: test Reflexive → Symmetric → Transitive in this order, give one counter-example to say "not".',
 'Onto proof: solve y = f(x) for x and show that x lies in the domain.'],
solved=[
 dict(q=r'Show that $R=\{(a,b): a,b\in\mathbb Z,\ 3 \mid (a-b)\}$ is an equivalence relation on $\mathbb Z$.', m=3, steps=[
  (r'Reflexive: $a-a=0$ is divisible by 3, so $(a,a)\in R$', '1'),
  (r'Symmetric: $3\mid(a-b)\Rightarrow 3\mid-(a-b)=(b-a)$, so $(b,a)\in R$', '1'),
  (r'Transitive: $3\mid(a-b)$ and $3\mid(b-c)\Rightarrow 3\mid(a-b)+(b-c)=(a-c)$. Hence R is an equivalence relation.', '1')], ans='R is reflexive, symmetric and transitive ⇒ equivalence'),
 dict(q=r'Show that $f:\mathbb R\to\mathbb R,\ f(x)=3x+2$ is a bijection.', m=2, steps=[
  (r'One-one: $3x_1+2=3x_2+2\Rightarrow x_1=x_2$', '1'),
  (r'Onto: for any $y\in\mathbb R$, $x=\dfrac{y-2}{3}\in\mathbb R$ and $f(x)=y$. Hence bijective.', '1')], ans='One-one and onto ⇒ bijective'),
 dict(q=r'Check whether $f:\mathbb N\to\mathbb N,\ f(x)=x^2$ is one-one and onto.', m=2, steps=[
  (r'One-one: $x_1^2=x_2^2\Rightarrow x_1=x_2$ (both positive) ✓', '1'),
  (r'Not onto: $2\in\mathbb N$ has no pre-image since $\sqrt2\notin\mathbb N$', '1')], ans='One-one but not onto'),
 dict(q=r'MCQ: The number of relations on a set with 3 elements is', m=1, steps=[(r'$2^{3\times3}=2^{9}=512$', '1')], ans='512'),
],
practice=[
 (r'Number of functions from $A=\{1,2,3\}$ to $B=\{a,b\}$.', r'$2^3=8$'),
 (r'Is $R=\{(1,1),(2,2),(3,3),(1,2)\}$ on $\{1,2,3\}$ reflexive, symmetric, transitive?', r'Reflexive ✓, Symmetric ✗, Transitive ✓'),
 (r'Show $f:\mathbb R\to\mathbb R,\ f(x)=x^3$ is bijective.', r'$x_1^3=x_2^3\Rightarrow x_1=x_2$; $x=\sqrt[3]{y}$ ⇒ onto'),
 (r'For $aRb \iff 4\mid(a-b)$ on $\mathbb Z$, write $[0]$.', r'$\{\dots,-8,-4,0,4,8,\dots\}$'),
 (r'Number of one-one functions from $\{1,2,3\}$ to $\{a,b,c,d\}$.', r'${}^4P_3=24$'),
 (r'Is $f(x)=|x|,\ \mathbb R\to\mathbb R$ one-one? onto?', r'Neither ($f(1)=f(-1)$; $-1$ has no pre-image)'),
 (r'Check $R=\{(a,b): a\le b^2\}$ on $\mathbb R$.', r'Not reflexive ($\tfrac12\not\le\tfrac14$), not symmetric, not transitive'),
 (r'$R=\{(a,b): |a-b|\text{ even}\}$ on $\{1,2,3,4,5\}$: write the equivalence classes.', r'$\{1,3,5\}$ and $\{2,4\}$'),
]))

CH.append(dict(n=2, name='Inverse Trigonometric Functions', unit='Unit I · 8 marks (with Ch 1)', formulas=[
 ('Principal value branches', r'$\sin^{-1}:[-1,1]\to[-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ · $\cos^{-1}:[-1,1]\to[0,\pi]$ · $\tan^{-1}:\mathbb R\to(-\tfrac{\pi}{2},\tfrac{\pi}{2})$'),
 ('', r'$\cot^{-1}:\mathbb R\to(0,\pi)$ · $\sec^{-1}:[0,\pi]-\{\tfrac{\pi}{2}\}$ · $\csc^{-1}:[-\tfrac{\pi}{2},\tfrac{\pi}{2}]-\{0\}$'),
 ('Negative arguments', r'$\sin^{-1}(-x)=-\sin^{-1}x$, $\tan^{-1}(-x)=-\tan^{-1}x$, $\csc^{-1}(-x)=-\csc^{-1}x$'),
 ('', r'$\cos^{-1}(-x)=\pi-\cos^{-1}x$, $\sec^{-1}(-x)=\pi-\sec^{-1}x$, $\cot^{-1}(-x)=\pi-\cot^{-1}x$'),
 ('Complementary pairs', r'$\sin^{-1}x+\cos^{-1}x=\tfrac{\pi}{2}$, $\tan^{-1}x+\cot^{-1}x=\tfrac{\pi}{2}$'),
 ('Self-cancelling', r'$\sin^{-1}(\sin\theta)=\theta$ only if $\theta\in[-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ (otherwise shift into the branch)'),
], tricks=['Answer must lie inside the principal branch — sabse common galti yahi hai.',
 'cos⁻¹, sec⁻¹, cot⁻¹ of a negative → "π minus"; baaki → "minus".'],
solved=[
 dict(q=r'Find the principal value of $\sin^{-1}\left(-\tfrac12\right)$.', m=1, steps=[(r'$\sin^{-1}(-\tfrac12)=-\sin^{-1}\tfrac12=-\tfrac{\pi}{6}$', '1')], ans='−π/6'),
 dict(q=r'Find the principal value of $\cos^{-1}\left(-\tfrac12\right)$.', m=1, steps=[(r'$\pi-\cos^{-1}\tfrac12=\pi-\tfrac{\pi}{3}=\tfrac{2\pi}{3}$', '1')], ans='2π/3'),
 dict(q=r'Evaluate $\tan^{-1}(1)+\cos^{-1}\left(-\tfrac12\right)+\sin^{-1}\left(-\tfrac12\right)$.', m=2, steps=[
  (r'$=\tfrac{\pi}{4}+\tfrac{2\pi}{3}-\tfrac{\pi}{6}$', '1'), (r'$=\tfrac{3\pi+8\pi-2\pi}{12}=\tfrac{9\pi}{12}=\tfrac{3\pi}{4}$', '1')], ans='3π/4'),
 dict(q=r'Find the domain of $\sin^{-1}(2x-1)$.', m=2, steps=[(r'$-1\le 2x-1\le 1$', '1'), (r'$0\le 2x\le 2\Rightarrow 0\le x\le 1$', '1')], ans='[0, 1]'),
],
practice=[
 (r'$\cos^{-1}\left(\cos\tfrac{7\pi}{6}\right)$', r'$\tfrac{5\pi}{6}$'),
 (r'$\sin^{-1}\left(\sin\tfrac{3\pi}{5}\right)$', r'$\tfrac{2\pi}{5}$'),
 (r'$\tan^{-1}\sqrt3-\sec^{-1}(-2)$', r'$-\tfrac{\pi}{3}$'),
 (r'Principal value of $\csc^{-1}(2)$', r'$\tfrac{\pi}{6}$'),
 (r'Domain of $\cos^{-1}(x^2-4)$', r'$[-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]$'),
 (r'$\cot^{-1}(-1)$', r'$\tfrac{3\pi}{4}$'),
 (r'$\sin\left(\tfrac{\pi}{3}-\sin^{-1}\left(-\tfrac12\right)\right)$', r'$1$'),
 (r'Range of the principal branch of $\sec^{-1}$', r'$[0,\pi]-\{\tfrac{\pi}{2}\}$'),
]))

CH.append(dict(n=3, name='Matrices', unit='Unit II · 10 marks (with Ch 4)', formulas=[
 ('Basics', r'Order $m\times n$; $AB$ defined iff columns of $A$ = rows of $B$; in general $AB\ne BA$'),
 ('Transpose', r"$(A')'=A$, $(A+B)'=A'+B'$, $(kA)'=kA'$, $(AB)'=B'A'$"),
 ('Symmetric / skew', r"Symmetric: $A'=A$ · Skew-symmetric: $A'=-A$ (diagonal entries 0)"),
 ('Split any square matrix', r"$A=\tfrac12(A+A')+\tfrac12(A-A')$ = symmetric + skew-symmetric"),
 ('Inverse', r'$AB=BA=I\Rightarrow B=A^{-1}$; $(AB)^{-1}=B^{-1}A^{-1}$'),
 ('Equality', r'Two matrices are equal iff same order and corresponding entries equal'),
], tricks=['Matrix equation questions: compare entries one by one, write each equation separately.',
 'A² − kA + cI = O type: find A² first, then substitute — show every matrix.'],
solved=[
 dict(q=r'If $A=\begin{bmatrix}2&3\\1&4\end{bmatrix}$, show that $A^2-6A+5I=O$.', m=3, steps=[
  (r'$A^2=\begin{bmatrix}7&18\\6&19\end{bmatrix}$', '1'), (r'$6A=\begin{bmatrix}12&18\\6&24\end{bmatrix}$, $5I=\begin{bmatrix}5&0\\0&5\end{bmatrix}$', '1'),
  (r'$A^2-6A+5I=\begin{bmatrix}7-12+5&0\\0&19-24+5\end{bmatrix}=O$', '1')], ans='Shown: A² − 6A + 5I = O'),
 dict(q=r'Express $A=\begin{bmatrix}3&5\\1&-1\end{bmatrix}$ as the sum of a symmetric and a skew-symmetric matrix.', m=3, steps=[
  (r"$A'=\begin{bmatrix}3&1\\5&-1\end{bmatrix}$", '½'), (r"$P=\tfrac12(A+A')=\begin{bmatrix}3&3\\3&-1\end{bmatrix}$, $P'=P$ ✓", '1'),
  (r"$Q=\tfrac12(A-A')=\begin{bmatrix}0&2\\-2&0\end{bmatrix}$, $Q'=-Q$ ✓", '1'), (r'$A=P+Q$', '½')], ans='A = P (symmetric) + Q (skew)'),
 dict(q=r"If $A$ is $3\times4$ and both $A'B$ and $BA'$ are defined, find the order of $B$.", m=1, steps=[(r"$A'$ is $4\times3$: $A'B$ defined ⇒ $B$ has 3 rows; $BA'$ defined ⇒ $B$ has 4 columns", '1')], ans='3 × 4'),
 dict(q=r'Find $x,y$: $2\begin{bmatrix}x&5\\7&y-3\end{bmatrix}+\begin{bmatrix}3&-4\\1&2\end{bmatrix}=\begin{bmatrix}7&6\\15&14\end{bmatrix}$', m=2, steps=[
  (r'$2x+3=7\Rightarrow x=2$', '1'), (r'$2(y-3)+2=14\Rightarrow y=9$', '1')], ans='x = 2, y = 9'),
],
practice=[
 (r"Write $A'$ for $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$", r'$\begin{bmatrix}1&3\\2&4\end{bmatrix}$'),
 (r'$\begin{bmatrix}0&a\\-2&0\end{bmatrix}$ is skew-symmetric. Find $a$.', r'$a=2$'),
 (r'If $A=\begin{bmatrix}1&1\\1&1\end{bmatrix}$, find $A^2$.', r'$\begin{bmatrix}2&2\\2&2\end{bmatrix}=2A$'),
 (r'Find $AB$: $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$, $B=\begin{bmatrix}3&0\\1&2\end{bmatrix}$', r'$\begin{bmatrix}5&4\\1&2\end{bmatrix}$'),
 (r'$A$ is $2\times3$, $B$ is $3\times2$. Order of $AB$?', r'$2\times2$'),
 (r'Show $A^2-2A-3I=O$ for $A=\begin{bmatrix}1&2\\2&1\end{bmatrix}$', r'$A^2=\begin{bmatrix}5&4\\4&5\end{bmatrix}$ ⇒ shown'),
 (r'Number of $2\times2$ matrices with entries 0 or 1', r'$2^4=16$'),
 (r'If $A=\mathrm{diag}(2,-1,3)$, find $A^2$.', r'$\mathrm{diag}(4,1,9)$'),
]))

CH.append(dict(n=4, name='Determinants', unit='Unit II · 10 marks (with Ch 3)', formulas=[
 ('Properties', r"$|A'|=|A|$, $|AB|=|A||B|$, $|kA|=k^{n}|A|$ for $n\times n$"),
 ('Adjoint & inverse', r'$A(\mathrm{adj}A)=|A|I$, $A^{-1}=\dfrac{\mathrm{adj}A}{|A|}$ ($|A|\ne0$), $|\mathrm{adj}A|=|A|^{n-1}$'),
 ('2×2 shortcut', r'$\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$'),
 ('Area of triangle', r'$\Delta=\tfrac12\left|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\right|$; $\Delta=0$ ⇒ collinear'),
 ('System AX = B', r'$|A|\ne0$: unique solution $X=A^{-1}B$. $|A|=0$: check $(\mathrm{adj}A)B$ — $\ne O$ inconsistent, $=O$ infinite/none'),
 ('Singular', r'$|A|=0$ ⇒ singular (no inverse)'),
], tricks=['5-mark AX = B: write A, X, B → |A| → adj A → A⁻¹ → X. Each step has marks.',
 'Area with "k": put the modulus, so you get two values of k.'],
solved=[
 dict(q=r'$A$ is $3\times3$ with $|A|=4$. Find $|2A|$ and $|\mathrm{adj}A|$.', m=2, steps=[(r'$|2A|=2^3\cdot4=32$', '1'), (r'$|\mathrm{adj}A|=|A|^{2}=16$', '1')], ans='32 and 16'),
 dict(q=r'Find the area of the triangle with vertices $(1,0),(6,0),(4,3)$.', m=2, steps=[
  (r'$\Delta=\tfrac12|1(0-3)+6(3-0)+4(0-0)|$', '1'), (r'$=\tfrac12|-3+18|=\tfrac{15}{2}$', '1')], ans='7.5 sq units'),
 dict(q=r'Find $A^{-1}$ for $A=\begin{bmatrix}2&3\\1&-4\end{bmatrix}$.', m=2, steps=[(r'$|A|=-8-3=-11$', '½'), (r'$\mathrm{adj}A=\begin{bmatrix}-4&-3\\-1&2\end{bmatrix}$', '1'), (r'$A^{-1}=-\tfrac{1}{11}\begin{bmatrix}-4&-3\\-1&2\end{bmatrix}$', '½')], ans='A⁻¹ = −(1/11)·adj A'),
 dict(q=r'Solve by matrix method: $x+y+z=6,\ y+3z=11,\ x-2y+z=0$.', m=5, steps=[
  (r'$A=\begin{bmatrix}1&1&1\\0&1&3\\1&-2&1\end{bmatrix}$, $B=\begin{bmatrix}6\\11\\0\end{bmatrix}$', '½'),
  (r'$|A|=1(1+6)-1(0-3)+1(0-1)=9\ne0$', '1'),
  (r'$\mathrm{adj}A=\begin{bmatrix}7&-3&2\\3&0&-3\\-1&3&1\end{bmatrix}$', '2'),
  (r'$X=A^{-1}B=\tfrac19\begin{bmatrix}42-33+0\\18+0+0\\-6+33+0\end{bmatrix}=\tfrac19\begin{bmatrix}9\\18\\27\end{bmatrix}$', '1'),
  (r'$x=1,\ y=2,\ z=3$', '½')], ans='x = 1, y = 2, z = 3'),
],
practice=[
 (r'$\begin{vmatrix}2&4\\-5&-1\end{vmatrix}$', r'$18$'),
 (r'Find $x$: $\begin{vmatrix}x&2\\18&x\end{vmatrix}=\begin{vmatrix}6&2\\18&6\end{vmatrix}$', r'$x=\pm6$'),
 (r'$A$ is $2\times2$, $|A|=-3$. Find $|3A|$.', r'$-27$'),
 (r'$|A|=5$ for $3\times3$. Find $|\mathrm{adj}A|$.', r'$25$'),
 (r'Area of triangle $(-2,-3),(3,2),(-1,-8)$', r'$15$ sq units'),
 (r'Find $k$ if area of triangle $(k,0),(4,0),(0,2)$ is 4.', r'$k=0$ or $8$'),
 (r'Solve $2x+5y=1,\ 3x+2y=7$ by matrix method.', r'$x=3,\ y=-1$'),
 (r'Is $\begin{bmatrix}1&2\\2&4\end{bmatrix}$ singular?', r'Yes, determinant $=0$'),
]))

CH.append(dict(n=5, name='Continuity and Differentiability', unit='Unit III · Calculus 35 marks', formulas=[
 ('Continuity at x = a', r'$\lim_{x\to a^-}f=\lim_{x\to a^+}f=f(a)$'),
 ('Standard derivatives', r'$\tfrac{d}{dx}x^n=nx^{n-1}$, $e^x\to e^x$, $\log x\to\tfrac1x$, $\sin x\to\cos x$, $\tan x\to\sec^2x$, $\sec x\to\sec x\tan x$'),
 ('Inverse trig', r'$\tfrac{d}{dx}\sin^{-1}x=\tfrac{1}{\sqrt{1-x^2}}$, $\cos^{-1}x\to-\tfrac{1}{\sqrt{1-x^2}}$, $\tan^{-1}x\to\tfrac{1}{1+x^2}$'),
 ('Chain rule', r'$\tfrac{d}{dx}f(g(x))=f^{\prime}(g(x))\cdot g^{\prime}(x)$'),
 ('Logarithmic differentiation', r'$y=u^{v}$: $\log y=v\log u$, then differentiate both sides'),
 ('Parametric', r'$\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}$; second derivative $\dfrac{d^2y}{dx^2}=\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)\cdot\dfrac{dt}{dx}$'),
], tricks=['Piecewise "find k": equate LHL = RHL = f(a) — write all three values.',
 'xˣ, (sin x)^x type: hamesha log lo pehle.'],
solved=[
 dict(q=r'Find $k$ so that $f(x)=\begin{cases}kx+1,&x\le5\\3x-5,&x>5\end{cases}$ is continuous at $x=5$.', m=3, steps=[
  (r'LHL $=f(5)=5k+1$', '1'), (r'RHL $=\lim_{x\to5^+}(3x-5)=10$', '1'), (r'$5k+1=10\Rightarrow k=\tfrac95$', '1')], ans='k = 9/5'),
 dict(q=r'Differentiate $y=\sin(x^2+5)$.', m=2, steps=[(r'Chain rule: $\cos(x^2+5)\cdot\tfrac{d}{dx}(x^2+5)$', '1'), (r'$=2x\cos(x^2+5)$', '1')], ans='2x cos(x² + 5)'),
 dict(q=r'Find $\dfrac{dy}{dx}$ if $y=x^{\sin x}$.', m=3, steps=[
  (r'$\log y=\sin x\log x$', '1'), (r'$\tfrac1y\tfrac{dy}{dx}=\cos x\log x+\tfrac{\sin x}{x}$', '1'), (r'$\tfrac{dy}{dx}=x^{\sin x}\left(\cos x\log x+\tfrac{\sin x}{x}\right)$', '1')], ans='x^{sin x}(cos x·log x + sin x / x)'),
 dict(q=r'$x=a(\theta-\sin\theta),\ y=a(1-\cos\theta)$. Find $\dfrac{dy}{dx}$.', m=3, steps=[
  (r'$\tfrac{dx}{d\theta}=a(1-\cos\theta)$, $\tfrac{dy}{d\theta}=a\sin\theta$', '1'), (r'$\tfrac{dy}{dx}=\dfrac{\sin\theta}{1-\cos\theta}=\dfrac{2\sin\frac\theta2\cos\frac\theta2}{2\sin^2\frac\theta2}$', '1'), (r'$=\cot\tfrac{\theta}{2}$', '1')], ans='cot(θ/2)'),
 dict(q=r'If $y=e^{a\cos^{-1}x}$, show that $(1-x^2)y^{\prime\prime}-xy^{\prime}-a^2y=0$.', m=5, steps=[
  (r'$y_1=e^{a\cos^{-1}x}\cdot\dfrac{-a}{\sqrt{1-x^2}}\Rightarrow\sqrt{1-x^2}\,y_1=-ay$', '2'),
  (r'Square: $(1-x^2)y_1^2=a^2y^2$', '1'),
  (r'Differentiate: $(1-x^2)2y_1y_2-2xy_1^2=2a^2yy_1$', '1'),
  (r'Divide by $2y_1$: $(1-x^2)y_2-xy_1-a^2y=0$', '1')], ans='Shown'),
],
practice=[
 (r'$\tfrac{d}{dx}(\sin^3x)$', r'$3\sin^2x\cos x$'),
 (r'$\tfrac{d}{dx}\log(\sin x)$', r'$\cot x$'),
 (r'Find $k$: $f=\begin{cases}kx^2,&x\le2\\3,&x>2\end{cases}$ continuous at 2', r'$k=\tfrac34$'),
 (r'$x^2+xy+y^2=100$. Find $\tfrac{dy}{dx}$.', r'$-\dfrac{2x+y}{x+2y}$'),
 (r'$\tfrac{d}{dx}x^{x}$', r'$x^{x}(1+\log x)$'),
 (r'$x=at^2,\ y=2at$. Find $\tfrac{dy}{dx}$.', r'$\tfrac1t$'),
 (r'If $y=5\cos x-3\sin x$, show $y^{\prime\prime}+y=0$.', r'$y^{\prime\prime}=-5\cos x+3\sin x=-y$'),
 (r'$\tfrac{d}{dx}\sin^{-1}(2x\sqrt{1-x^2}),\ |x|<\tfrac{1}{\sqrt2}$', r'$\dfrac{2}{\sqrt{1-x^2}}$'),
]))

CH.append(dict(n=6, name='Applications of Derivatives', unit='Unit III · Calculus 35 marks', formulas=[
 ('Rate of change', r'$\dfrac{dA}{dt}=\dfrac{dA}{dr}\cdot\dfrac{dr}{dt}$ (always write units: cm²/s etc.)'),
 ('Increasing / decreasing', r"$f'(x)>0$ ⇒ increasing, $f'(x)<0$ ⇒ decreasing (on an interval)"),
 ('Critical points', r"$f'(c)=0$ or $f'$ not defined"),
 ('First derivative test', r"$f'$ changes $+\to-$: local max; $-\to+$: local min"),
 ('Second derivative test', r"$f'(c)=0$: $f''(c)<0$ max, $f''(c)>0$ min, $=0$ test fails"),
 ('Absolute max/min on [a, b]', r'Check $f$ at critical points AND at end points $a,b$'),
], tricks=['Max/min word problem: write the quantity in ONE variable first, then differentiate.',
 'Absolute max/min: end points kabhi mat bhoolna.'],
solved=[
 dict(q=r'The radius of a circle increases at $0.7$ cm/s. Find the rate of increase of its circumference.', m=2, steps=[(r'$C=2\pi r\Rightarrow\tfrac{dC}{dt}=2\pi\tfrac{dr}{dt}$', '1'), (r'$=2\pi(0.7)=1.4\pi$ cm/s', '1')], ans='1.4π cm/s'),
 dict(q=r'Find intervals where $f(x)=2x^3-3x^2-36x+7$ is increasing / decreasing.', m=3, steps=[
  (r"$f'(x)=6x^2-6x-36=6(x-3)(x+2)$", '1'), (r"$f'=0$ at $x=-2,3$", '½'),
  (r"$f'>0$ on $(-\infty,-2)\cup(3,\infty)$: increasing; $f'<0$ on $(-2,3)$: decreasing", '1½')], ans='Inc: (−∞,−2)∪(3,∞); Dec: (−2,3)'),
 dict(q=r'Find the absolute max and min of $f(x)=2x^3-15x^2+36x+1$ on $[1,5]$.', m=3, steps=[
  (r"$f'(x)=6(x-2)(x-3)=0\Rightarrow x=2,3$", '1'), (r'$f(1)=24,\ f(2)=29,\ f(3)=28,\ f(5)=56$', '1½'), (r'Max $=56$ at $x=5$; Min $=24$ at $x=1$', '½')], ans='Max 56 (x = 5), Min 24 (x = 1)'),
 dict(q=r'From a square sheet of side 18 cm, equal squares are cut from each corner and the sides folded to make an open box. Find the side of the square cut for maximum volume.', m=5, steps=[
  (r'Let side cut $=x$: $V=x(18-2x)^2$', '1'),
  (r"$V'=(18-2x)^2-4x(18-2x)=(18-2x)(18-6x)$", '1½'),
  (r"$V'=0\Rightarrow x=3$ ($x=9$ rejected, gives $V=0$)", '1'),
  (r"$V''=24x-144$, $V''(3)=-72<0$ ⇒ maximum", '1'),
  (r'$V_{\max}=3\times12^2=432$ cm³', '½')], ans='x = 3 cm, V = 432 cm³'),
],
practice=[
 (r'$r=10$ cm, $\tfrac{dr}{dt}=3$ cm/s. Find $\tfrac{dA}{dt}$ for a circle.', r'$60\pi$ cm²/s'),
 (r'Where is $f(x)=x^2-4x+6$ increasing?', r'$(2,\infty)$'),
 (r'Maximum value of $\sin x+\cos x$', r'$\sqrt2$'),
 (r'Local extrema of $f(x)=x^3-3x$', r'Max 2 at $x=-1$; Min $-2$ at $x=1$'),
 (r'Show $f(x)=e^{x}$ is increasing on $\mathbb R$.', r"$f'(x)=e^x>0$"),
 (r'Cube volume increases at 9 cm³/s. Rate of surface area when edge = 10 cm?', r'$3.6$ cm²/s'),
 (r'Minimum value of $x^2+\dfrac{16}{x^2}$', r'$8$ (at $x^2=4$)'),
 (r'Maximum of $f(x)=-(x-1)^2+10$', r'$10$ at $x=1$'),
]))

CH.append(dict(n=7, name='Integrals', unit='Unit III · Calculus 35 marks (biggest chapter)', formulas=[
 ('Standard', r'$\int x^n dx=\tfrac{x^{n+1}}{n+1}$, $\int\tfrac{dx}{x}=\log|x|$, $\int e^x=e^x$, $\int\sin x=-\cos x$, $\int\sec^2x=\tan x$'),
 ('Special (a)', r'$\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa$, $\int\dfrac{dx}{x^2-a^2}=\dfrac1{2a}\log\left|\dfrac{x-a}{x+a}\right|$, $\int\dfrac{dx}{a^2-x^2}=\dfrac1{2a}\log\left|\dfrac{a+x}{a-x}\right|$'),
 ('Special (√)', r'$\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa$, $\int\dfrac{dx}{\sqrt{x^2\pm a^2}}=\log\left|x+\sqrt{x^2\pm a^2}\right|$'),
 ('√ forms', r'$\int\sqrt{a^2-x^2}\,dx=\tfrac x2\sqrt{a^2-x^2}+\tfrac{a^2}{2}\sin^{-1}\tfrac xa$'),
 ('By parts / shortcut', r'$\int uv\,dx=u\int v-\int(u^{\prime}\int v)$ (ILATE) · $\int e^x[f+f^{\prime}]dx=e^xf+C$'),
 ('Definite properties', r'$\int_0^a f(x)dx=\int_0^a f(a-x)dx$ · $\int_{-a}^{a}f=2\int_0^a f$ (even), $=0$ (odd)'),
], tricks=['5 most asked types: substitution, partial fractions, by parts, quadratic in denominator, f(a − x) property.',
 'Definite: label I as (1) and (2), add — examiner gives step marks there.'],
solved=[
 dict(q=r'$\displaystyle\int\frac{\sin(\log x)}{x}\,dx$', m=2, steps=[(r'Put $t=\log x$, $dt=\tfrac{dx}{x}$', '1'), (r'$\int\sin t\,dt=-\cos t+C=-\cos(\log x)+C$', '1')], ans='−cos(log x) + C'),
 dict(q=r'$\displaystyle\int\frac{3x-1}{(x-1)(x-2)(x-3)}\,dx$', m=3, steps=[
  (r'$\dfrac{3x-1}{(x-1)(x-2)(x-3)}=\dfrac{A}{x-1}+\dfrac{B}{x-2}+\dfrac{C}{x-3}$', '½'),
  (r'$x=1: A=1$; $x=2: B=-5$; $x=3: C=4$', '1½'),
  (r'$=\log|x-1|-5\log|x-2|+4\log|x-3|+C$', '1')], ans='log|x−1| − 5log|x−2| + 4log|x−3| + C'),
 dict(q=r'$\displaystyle\int e^{x}(\sin x+\cos x)\,dx$', m=2, steps=[(r'$f=\sin x$, $f^{\prime}=\cos x$: form $e^x[f+f^{\prime}]$', '1'), (r'$=e^{x}\sin x+C$', '1')], ans='eˣ sin x + C'),
 dict(q=r'$\displaystyle\int\frac{dx}{\sqrt{x^2+2x+2}}$', m=3, steps=[(r'$x^2+2x+2=(x+1)^2+1$', '1'), (r'$\int\dfrac{dx}{\sqrt{(x+1)^2+1}}$', '1'), (r'$=\log\left|x+1+\sqrt{x^2+2x+2}\right|+C$', '1')], ans='log|x + 1 + √(x² + 2x + 2)| + C'),
 dict(q=r'$\displaystyle\int_0^{\pi}\frac{x}{1+\sin x}\,dx$', m=5, steps=[
  (r'$I=\int_0^\pi\dfrac{x}{1+\sin x}dx$ ...(1); using $f(\pi-x)$: $I=\int_0^\pi\dfrac{\pi-x}{1+\sin x}dx$ ...(2)', '1'),
  (r'(1)+(2): $2I=\pi\int_0^\pi\dfrac{dx}{1+\sin x}$', '1'),
  (r'$=\pi\int_0^\pi\dfrac{1-\sin x}{\cos^2x}dx=\pi\int_0^\pi(\sec^2x-\sec x\tan x)dx$', '1'),
  (r'$=\pi\left[\tan x-\sec x\right]_0^\pi=\pi[(0+1)-(0-1)]=2\pi$', '1½'),
  (r'$I=\pi$', '½')], ans='π'),
],
practice=[
 (r'$\int\dfrac{x}{x^2+1}dx$', r'$\tfrac12\log(x^2+1)+C$'),
 (r'$\int\tan^2x\,dx$', r'$\tan x-x+C$'),
 (r'$\int x^2e^{x}dx$', r'$e^{x}(x^2-2x+2)+C$'),
 (r'$\int\dfrac{dx}{x^2-9}$', r'$\tfrac16\log\left|\dfrac{x-3}{x+3}\right|+C$'),
 (r'$\int\sqrt{4-x^2}\,dx$', r'$\tfrac x2\sqrt{4-x^2}+2\sin^{-1}\tfrac x2+C$'),
 (r'$\int_0^{\pi/2}\sin^2x\,dx$', r'$\tfrac{\pi}{4}$'),
 (r'$\int_0^{2}(x^2+1)dx$', r'$\tfrac{14}{3}$'),
 (r'$\int_{-\pi/2}^{\pi/2}\sin^7x\,dx$', r'$0$ (odd function)'),
]))

CH.append(dict(n=8, name='Applications of Integrals', unit='Unit III · Calculus 35 marks', formulas=[
 ('Area under a curve', r'$A=\int_a^b y\,dx$ (region between curve, x-axis, $x=a$, $x=b$) or $\int_c^d x\,dy$'),
 ('Below the axis', r'If the curve is below the x-axis, take $\left|\int y\,dx\right|$'),
 ('Circle', r'$x^2+y^2=a^2$: area $=4\int_0^a\sqrt{a^2-x^2}\,dx=\pi a^2$'),
 ('Ellipse', r'$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$: area $=4\cdot\dfrac ba\int_0^a\sqrt{a^2-x^2}\,dx=\pi ab$'),
 ('Parabola', r'$y^2=4ax$ is symmetric about x-axis: area $=2\int y\,dx$'),
], tricks=['Always draw a rough sketch and shade — 1 mark is often for the figure.',
 'Use symmetry: find one quadrant, multiply.'],
solved=[
 dict(q=r'Find the area enclosed by the ellipse $\dfrac{x^2}{16}+\dfrac{y^2}{9}=1$.', m=5, steps=[
  (r'Sketch; by symmetry, area $=4\times$ (first quadrant)', '1'),
  (r'$y=\tfrac34\sqrt{16-x^2}$', '½'),
  (r'$A=4\int_0^4\tfrac34\sqrt{16-x^2}\,dx=3\left[\tfrac x2\sqrt{16-x^2}+8\sin^{-1}\tfrac x4\right]_0^4$', '2'),
  (r'$=3\left[0+8\cdot\tfrac{\pi}{2}\right]=12\pi$', '1½')], ans='12π sq units'),
 dict(q=r'Find the area of the region bounded by $y^2=4x$ and the line $x=3$.', m=3, steps=[
  (r'Symmetric about x-axis: $A=2\int_0^3 2\sqrt x\,dx$', '1'), (r'$=4\cdot\tfrac23\left[x^{3/2}\right]_0^3=\tfrac83\cdot3\sqrt3$', '1½'), (r'$=8\sqrt3$', '½')], ans='8√3 sq units'),
 dict(q=r'Find the area under $y=x^2$ between $x=1$ and $x=2$.', m=2, steps=[(r'$\int_1^2x^2dx=\left[\tfrac{x^3}{3}\right]_1^2$', '1'), (r'$=\tfrac83-\tfrac13=\tfrac73$', '1')], ans='7/3 sq units'),
 dict(q=r'Find the area of the circle $x^2+y^2=a^2$.', m=3, steps=[(r'$A=4\int_0^a\sqrt{a^2-x^2}\,dx$', '1'), (r'$=4\left[\tfrac x2\sqrt{a^2-x^2}+\tfrac{a^2}{2}\sin^{-1}\tfrac xa\right]_0^a$', '1'), (r'$=4\cdot\tfrac{a^2}{2}\cdot\tfrac{\pi}{2}=\pi a^2$', '1')], ans='πa² sq units'),
],
practice=[
 (r'Area under $y=x$ from $x=0$ to $2$', r'$2$'),
 (r'Area bounded by $y=x^2$, x-axis, $x=0$, $x=3$', r'$9$'),
 (r'Area of $x^2+y^2=4$ in the first quadrant', r'$\pi$'),
 (r'Area of $y^2=9x$, $x=2$ to $x=4$, first quadrant', r'$16-4\sqrt2$'),
 (r'Area bounded by $x^2=4y$, $y=1$, $y=4$ (first quadrant)', r'$\tfrac{28}{3}$'),
 (r'Area of ellipse $\tfrac{x^2}{4}+\tfrac{y^2}{9}=1$', r'$6\pi$'),
 (r'Area under $y=\sin x$, $0\le x\le\pi$', r'$2$'),
 (r'Area bounded by $y=|x|$, $x=-1$, $x=1$ and x-axis', r'$1$'),
]))

CH.append(dict(n=9, name='Differential Equations', unit='Unit III · Calculus 35 marks', formulas=[
 ('Order & degree', r'Order = highest derivative; degree = its power (only when the DE is a polynomial in derivatives)'),
 ('Variable separable', r'$\dfrac{dy}{dx}=f(x)g(y)\Rightarrow\int\dfrac{dy}{g(y)}=\int f(x)dx+C$'),
 ('Homogeneous', r'$\dfrac{dy}{dx}=F\!\left(\dfrac yx\right)$: put $y=vx$, $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$'),
 ('Linear', r'$\dfrac{dy}{dx}+Py=Q$: I.F. $=e^{\int P\,dx}$, solution $y\cdot\text{I.F.}=\int Q\cdot\text{I.F.}\,dx+C$'),
 ('Linear in x', r'$\dfrac{dx}{dy}+P_1x=Q_1$: I.F. $=e^{\int P_1dy}$, $x\cdot\text{I.F.}=\int Q_1\cdot\text{I.F.}\,dy+C$'),
], tricks=['First identify the type (separable / homogeneous / linear) and WRITE it — 1 step mark.',
 'Linear DE: get the coefficient of dy/dx to 1 before finding P.'],
solved=[
 dict(q=r"Order and degree of $\left(y'''\right)^2+\left(y''\right)^3+y=0$.", m=1, steps=[(r'Highest derivative $y^{\prime\prime\prime}$ ⇒ order 3; its power 2 ⇒ degree 2', '1')], ans='Order 3, degree 2'),
 dict(q=r'Solve $\dfrac{dy}{dx}=\dfrac{1+y^2}{1+x^2}$.', m=3, steps=[(r'Separate: $\dfrac{dy}{1+y^2}=\dfrac{dx}{1+x^2}$', '1'), (r'Integrate: $\tan^{-1}y=\tan^{-1}x+C$', '2')], ans='tan⁻¹y = tan⁻¹x + C'),
 dict(q=r'Solve $(x-y)\,dy-(x+y)\,dx=0$.', m=5, steps=[
  (r'$\dfrac{dy}{dx}=\dfrac{x+y}{x-y}$ — homogeneous; put $y=vx$', '1'),
  (r'$v+x\dfrac{dv}{dx}=\dfrac{1+v}{1-v}\Rightarrow x\dfrac{dv}{dx}=\dfrac{1+v^2}{1-v}$', '1'),
  (r'$\int\dfrac{1-v}{1+v^2}dv=\int\dfrac{dx}{x}$', '1'),
  (r'$\tan^{-1}v-\tfrac12\log(1+v^2)=\log|x|+C$', '1'),
  (r'$\tan^{-1}\dfrac yx=\tfrac12\log(x^2+y^2)+C$', '1')], ans='tan⁻¹(y/x) = log√(x² + y²) + C'),
 dict(q=r'Solve $\dfrac{dy}{dx}+2y=\sin x$.', m=5, steps=[
  (r'Linear with $P=2,\ Q=\sin x$; I.F. $=e^{2x}$', '1'),
  (r'$y\,e^{2x}=\int e^{2x}\sin x\,dx$', '1'),
  (r'$\int e^{2x}\sin x\,dx=\dfrac{e^{2x}(2\sin x-\cos x)}{5}$ (by parts twice)', '2'),
  (r'$y=\dfrac{2\sin x-\cos x}{5}+Ce^{-2x}$', '1')], ans='y = (2sin x − cos x)/5 + Ce^{−2x}'),
],
practice=[
 (r"Order & degree of $y''+(y')^2+2y=0$", r'Order 2, degree 1'),
 (r'Solve $\tfrac{dy}{dx}=e^{x+y}$', r'$e^{x}+e^{-y}=C$'),
 (r'Solve $x\tfrac{dy}{dx}+y=x^2$', r'$xy=\tfrac{x^3}{3}+C$'),
 (r'I.F. of $\tfrac{dy}{dx}-y=\cos x$', r'$e^{-x}$'),
 (r'Solve $\tfrac{dy}{dx}=\tfrac yx$', r'$y=Cx$'),
 (r'Solve $\tfrac{dy}{dx}+y=1$', r'$y=1+Ce^{-x}$'),
 (r"Degree of $(y'')^2+\cos(y')=0$", r'Not defined'),
 (r'Solve $\tfrac{dy}{dx}=\tfrac{x+1}{2-y}$', r'$2y-\tfrac{y^2}{2}=\tfrac{x^2}{2}+x+C$'),
]))

CH.append(dict(n=10, name='Vector Algebra', unit='Unit IV · 14 marks (with Ch 11)', formulas=[
 ('Magnitude & unit vector', r'$|\vec a|=\sqrt{a_1^2+a_2^2+a_3^2}$, $\hat a=\dfrac{\vec a}{|\vec a|}$'),
 ('Section formula', r'Internal $m:n$: $\dfrac{m\vec b+n\vec a}{m+n}$'),
 ('Dot product', r'$\vec a\cdot\vec b=|\vec a||\vec b|\cos\theta=a_1b_1+a_2b_2+a_3b_3$; $\perp$ ⇔ $\vec a\cdot\vec b=0$'),
 ('Projection', r'Projection of $\vec a$ on $\vec b=\dfrac{\vec a\cdot\vec b}{|\vec b|}$'),
 ('Cross product', r'$|\vec a\times\vec b|=|\vec a||\vec b|\sin\theta$; parallel ⇔ $\vec a\times\vec b=\vec 0$'),
 ('Areas', r'Parallelogram (adjacent sides) $=|\vec a\times\vec b|$; triangle $=\tfrac12|\overrightarrow{AB}\times\overrightarrow{AC}|$'),
], tricks=['Cross product: write the 3×3 determinant with î ĵ k̂ in the first row.',
 '|a + b| = |a − b| ⇒ a ⟂ b (very common 1-mark).'],
solved=[
 dict(q=r'Unit vector along $\vec a=2\hat i+3\hat j+\hat k$.', m=1, steps=[(r'$|\vec a|=\sqrt{14}$, $\hat a=\tfrac{1}{\sqrt{14}}(2\hat i+3\hat j+\hat k)$', '1')], ans='(2î + 3ĵ + k̂)/√14'),
 dict(q=r'Angle between $\vec a=\hat i+\hat j-\hat k$ and $\vec b=\hat i-\hat j+\hat k$.', m=2, steps=[(r'$\vec a\cdot\vec b=1-1-1=-1$, $|\vec a|=|\vec b|=\sqrt3$', '1'), (r'$\cos\theta=-\tfrac13\Rightarrow\theta=\cos^{-1}\left(-\tfrac13\right)$', '1')], ans='θ = cos⁻¹(−1/3)'),
 dict(q=r'Projection of $\vec a=2\hat i+3\hat j+2\hat k$ on $\vec b=\hat i+2\hat j+\hat k$.', m=2, steps=[(r'$\vec a\cdot\vec b=2+6+2=10$, $|\vec b|=\sqrt6$', '1'), (r'Projection $=\tfrac{10}{\sqrt6}=\tfrac{5\sqrt6}{3}$', '1')], ans='5√6/3'),
 dict(q=r'Area of triangle with vertices $A(1,1,1),B(1,2,3),C(2,3,1)$.', m=3, steps=[
  (r'$\overrightarrow{AB}=\hat j+2\hat k$, $\overrightarrow{AC}=\hat i+2\hat j$', '1'),
  (r'$\overrightarrow{AB}\times\overrightarrow{AC}=-4\hat i+2\hat j-\hat k$', '1'),
  (r'Area $=\tfrac12\sqrt{16+4+1}=\tfrac{\sqrt{21}}{2}$', '1')], ans='√21/2 sq units'),
],
practice=[
 (r'$|\hat i+\hat j+\hat k|$', r'$\sqrt3$'),
 (r'Find $\lambda$ if $2\hat i+\lambda\hat j+\hat k\perp\hat i-2\hat j+3\hat k$', r'$\lambda=\tfrac52$'),
 (r'$|\vec a|=2,|\vec b|=3,\theta=\tfrac\pi3$. Find $\vec a\cdot\vec b$.', r'$3$'),
 (r'Unit vector $\perp$ to $\hat i+\hat j+\hat k$ and $\hat i+2\hat j+3\hat k$', r'$\pm\tfrac{1}{\sqrt6}(\hat i-2\hat j+\hat k)$'),
 (r'Area of parallelogram with sides $3\hat i+\hat j+4\hat k$, $\hat i-\hat j+\hat k$', r'$\sqrt{42}$'),
 (r'If $|\vec a+\vec b|=|\vec a-\vec b|$, then?', r'$\vec a\perp\vec b$'),
 (r'Point dividing $2\vec a+\vec b$ and $\vec a-3\vec b$ internally in $1:2$', r'$\tfrac{5\vec a-\vec b}{3}$'),
 (r'$|\vec a|=\sqrt3,|\vec b|=2,\ \vec a\cdot\vec b=\sqrt6$. Find $|\vec a\times\vec b|$.', r'$\sqrt6$'),
]))

CH.append(dict(n=11, name='Three Dimensional Geometry', unit='Unit IV · 14 marks (with Ch 10)', formulas=[
 ('Direction cosines', r'$l^2+m^2+n^2=1$; from DRs $a,b,c$: $l=\dfrac{a}{\sqrt{a^2+b^2+c^2}}$ etc.'),
 ('DRs through 2 points', r'$x_2-x_1,\ y_2-y_1,\ z_2-z_1$'),
 ('Equation of a line', r'$\vec r=\vec a+\lambda\vec b$ · $\dfrac{x-x_1}{a}=\dfrac{y-y_1}{b}=\dfrac{z-z_1}{c}$'),
 ('Angle between lines', r'$\cos\theta=\dfrac{|\vec b_1\cdot\vec b_2|}{|\vec b_1||\vec b_2|}$; $\perp$ ⇔ $a_1a_2+b_1b_2+c_1c_2=0$'),
 ('Shortest distance (skew)', r'$d=\dfrac{|(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)|}{|\vec b_1\times\vec b_2|}$'),
 ('Parallel lines', r'$d=\dfrac{|\vec b\times(\vec a_2-\vec a_1)|}{|\vec b|}$'),
], tricks=['SD question = 5 marks: write a₁, a₂, b₁, b₂ clearly first (1 mark).',
 'Cartesian → vector: point = numbers subtracted, direction = denominators.'],
solved=[
 dict(q=r'Direction cosines of a line with DRs $2,-1,-2$.', m=1, steps=[(r'$\sqrt{4+1+4}=3$ ⇒ $\tfrac23,-\tfrac13,-\tfrac23$', '1')], ans='2/3, −1/3, −2/3'),
 dict(q=r'Equation of the line through $(1,2,3)$ parallel to $3\hat i+2\hat j-2\hat k$.', m=2, steps=[(r'$\vec r=(\hat i+2\hat j+3\hat k)+\lambda(3\hat i+2\hat j-2\hat k)$', '1'), (r'$\dfrac{x-1}{3}=\dfrac{y-2}{2}=\dfrac{z-3}{-2}$', '1')], ans='Vector and Cartesian forms above'),
 dict(q=r'Angle between $\dfrac{x+3}{3}=\dfrac{y-1}{5}=\dfrac{z+3}{4}$ and $\dfrac{x+1}{1}=\dfrac{y-4}{1}=\dfrac{z-5}{2}$.', m=3, steps=[
  (r'$\vec b_1=(3,5,4)$, $\vec b_2=(1,1,2)$', '1'), (r'$\cos\theta=\dfrac{3+5+8}{\sqrt{50}\sqrt6}=\dfrac{16}{10\sqrt3}$', '1'), (r'$\theta=\cos^{-1}\dfrac{8\sqrt3}{15}$', '1')], ans='cos⁻¹(8√3/15)'),
 dict(q=r'Shortest distance between $\vec r=(\hat i+2\hat j+\hat k)+\lambda(\hat i-\hat j+\hat k)$ and $\vec r=(2\hat i-\hat j-\hat k)+\mu(2\hat i+\hat j+2\hat k)$.', m=5, steps=[
  (r'$\vec a_1=(1,2,1),\ \vec a_2=(2,-1,-1),\ \vec b_1=(1,-1,1),\ \vec b_2=(2,1,2)$', '1'),
  (r'$\vec b_1\times\vec b_2=-3\hat i+0\hat j+3\hat k$, $|\vec b_1\times\vec b_2|=3\sqrt2$', '1½'),
  (r'$\vec a_2-\vec a_1=\hat i-3\hat j-2\hat k$; dot product $=-3+0-6=-9$', '1'),
  (r'$d=\dfrac{|-9|}{3\sqrt2}=\dfrac{3}{\sqrt2}=\dfrac{3\sqrt2}{2}$', '1½')], ans='3√2/2 units'),
],
practice=[
 (r'Direction cosines of the x-axis', r'$1,0,0$'),
 (r'DRs of the line through $(-2,4,-5)$ and $(1,2,3)$', r'$3,-2,8$'),
 (r'DCs of a line equally inclined to the axes', r'$\pm\tfrac{1}{\sqrt3},\pm\tfrac{1}{\sqrt3},\pm\tfrac{1}{\sqrt3}$'),
 (r'Find $k$: $\tfrac{x-1}{-3}=\tfrac{y-2}{2k}=\tfrac{z-3}{2}$ and $\tfrac{x-1}{3k}=\tfrac{y-1}{1}=\tfrac{z-6}{-5}$ are $\perp$', r'$k=-\tfrac{10}{7}$'),
 (r'Vector form of $\tfrac{x-5}{3}=\tfrac{y+4}{7}=\tfrac{z-6}{2}$', r'$\vec r=5\hat i-4\hat j+6\hat k+\lambda(3\hat i+7\hat j+2\hat k)$'),
 (r'Angle between lines with DRs $2,2,1$ and $4,1,8$', r'$\cos^{-1}\tfrac23$'),
 (r'SD between $\vec r=\hat i+2\hat j-4\hat k+\lambda(2\hat i+3\hat j+6\hat k)$ and $\vec r=3\hat i+3\hat j-5\hat k+\mu(2\hat i+3\hat j+6\hat k)$', r'$\tfrac{\sqrt{293}}{7}$'),
 (r'Are lines with DRs $1,2,3$ and $2,4,6$ parallel?', r'Yes (proportional DRs)'),
]))

CH.append(dict(n=12, name='Linear Programming', unit='Unit V · 5 marks', formulas=[
 ('LPP', r'Maximise/minimise $Z=ax+by$ subject to linear constraints and $x,y\ge0$'),
 ('Feasible region', r'Common region of all constraints; optimal value occurs at a corner point'),
 ('Corner point method', r'Find all corner points → evaluate Z at each → pick max/min'),
 ('Unbounded region', r'For max $M$: check if $ax+by>M$ has points in the region; if not, $M$ is the max (similarly for min with $<$)'),
 ('Two corners equal', r'If Z is optimal at two corners, every point on the segment joining them is optimal'),
], tricks=['Draw the graph neatly with intercepts marked; shade the feasible region (1–2 marks).',
 'Make a table of corner points vs Z value.'],
solved=[
 dict(q=r'Maximise $Z=3x+4y$ subject to $x+y\le4,\ x,y\ge0$.', m=3, steps=[(r'Corners: $(0,0),(4,0),(0,4)$', '1'), (r'$Z=0,\ 12,\ 16$', '1'), (r'Max $Z=16$ at $(0,4)$', '1')], ans='16 at (0, 4)'),
 dict(q=r'Maximise $Z=5x+3y$ subject to $3x+5y\le15,\ 5x+2y\le10,\ x,y\ge0$.', m=5, steps=[
  (r'Graph both lines; feasible region is bounded', '1'),
  (r'Intersection: $3x+5y=15,\ 5x+2y=10\Rightarrow\left(\tfrac{20}{19},\tfrac{45}{19}\right)$', '1½'),
  (r'Corners: $(0,0),(2,0),(0,3),\left(\tfrac{20}{19},\tfrac{45}{19}\right)$', '½'),
  (r'$Z=0,\ 10,\ 9,\ \tfrac{235}{19}$', '1½'),
  (r'Max $Z=\tfrac{235}{19}$ at $\left(\tfrac{20}{19},\tfrac{45}{19}\right)$', '½')], ans='235/19'),
 dict(q=r'Minimise $Z=200x+500y$ subject to $x+2y\ge10,\ 3x+4y\le24,\ x,y\ge0$.', m=3, steps=[(r'Corners: $(0,5),(4,3),(0,6)$', '1'), (r'$Z=2500,\ 2300,\ 3000$', '1'), (r'Min $Z=2300$ at $(4,3)$', '1')], ans='2300 at (4, 3)'),
 dict(q=r'Corner points $(0,2),(3,0),(6,0),(6,8),(0,5)$; $Z=4x+6y$. Find max and min.', m=2, steps=[(r'$Z=12,12,24,72,30$', '1'), (r'Max 72 at $(6,8)$; Min 12 at every point of the segment joining $(0,2)$ and $(3,0)$', '1')], ans='Max 72, Min 12'),
],
practice=[
 (r'Max $Z=x+y$: $x+2y\le8,\ x,y\ge0$', r'$8$ at $(8,0)$'),
 (r'Min $Z=-3x+4y$: $x+2y\le8,\ 3x+2y\le12,\ x,y\ge0$', r'$-12$ at $(4,0)$'),
 (r'Max $Z=3x+2y$: $x+2y\le10,\ 3x+y\le15,\ x,y\ge0$', r'$18$ at $(4,3)$'),
 (r'In an LPP the optimal value occurs at a ___ of the feasible region.', r'corner point'),
 (r'Min $Z=3x+5y$: $x+3y\ge3,\ x+y\ge2,\ x,y\ge0$', r'$7$ at $\left(\tfrac32,\tfrac12\right)$'),
 (r'Max $Z=x+2y$: $x+2y\ge100,\ 2x-y\le0,\ 2x+y\le200,\ x,y\ge0$', r'$400$ at $(0,200)$'),
 (r'Corners $(0,0),(5,0),(3,4),(0,5)$; $Z=px+qy$ max at $(3,4)$ and $(0,5)$. Relation?', r'$q=3p$'),
 (r'Max $Z=4x+y$: $x+y\le50,\ 3x+y\le90,\ x,y\ge0$', r'$120$ at $(30,0)$'),
]))

CH.append(dict(n=13, name='Probability', unit='Unit VI · 8 marks', formulas=[
 ('Conditional', r'$P(A|B)=\dfrac{P(A\cap B)}{P(B)},\ P(B)\ne0$'),
 ('Multiplication', r'$P(A\cap B)=P(A)P(B|A)=P(B)P(A|B)$'),
 ('Independent events', r"$P(A\cap B)=P(A)P(B)$; then $A',B'$ are also independent"),
 ('Total probability', r'$P(A)=\sum P(E_i)P(A|E_i)$ ($E_i$ partition the sample space)'),
 ('Bayes\u2019 theorem', r'$P(E_i|A)=\dfrac{P(E_i)P(A|E_i)}{\sum_j P(E_j)P(A|E_j)}$'),
 ('Random variable', r'$\sum p_i=1$; mean $E(X)=\sum x_ip_i$'),
], tricks=['Bayes: make a small table — Event | P(E) | P(A|E) | product. Board loves this.',
 'Independent ≠ mutually exclusive. Don’t mix them.'],
solved=[
 dict(q=r'$P(A)=0.8,\ P(B)=0.5,\ P(B|A)=0.4$. Find $P(A\cap B)$, $P(A|B)$, $P(A\cup B)$.', m=3, steps=[(r'$P(A\cap B)=0.8\times0.4=0.32$', '1'), (r'$P(A|B)=\tfrac{0.32}{0.5}=0.64$', '1'), (r'$P(A\cup B)=0.8+0.5-0.32=0.98$', '1')], ans='0.32, 0.64, 0.98'),
 dict(q=r'Bag I: 3 red, 4 black; Bag II: 5 red, 6 black. A bag is chosen at random and a red ball is drawn. Find the probability it came from Bag II.', m=3, steps=[
  (r'$P(E_1)=P(E_2)=\tfrac12$; $P(R|E_1)=\tfrac37$, $P(R|E_2)=\tfrac{5}{11}$', '1'),
  (r'$P(E_2|R)=\dfrac{\frac12\cdot\frac{5}{11}}{\frac12\cdot\frac37+\frac12\cdot\frac5{11}}$', '1'), (r'$=\dfrac{35}{68}$', '1')], ans='35/68'),
 dict(q=r'A test detects a disease 99% of the time; it gives a false positive for 0.5% of healthy people. 0.1% of people have the disease. Find P(disease | positive).', m=5, steps=[
  (r'$E_1$: disease, $E_2$: no disease, $A$: positive. $P(E_1)=0.001$, $P(E_2)=0.999$', '1'),
  (r'$P(A|E_1)=0.99$, $P(A|E_2)=0.005$', '1'),
  (r'$P(E_1|A)=\dfrac{0.001\times0.99}{0.001\times0.99+0.999\times0.005}$', '2'),
  (r'$=\dfrac{0.00099}{0.005985}=\dfrac{22}{133}$', '1')], ans='22/133'),
 dict(q=r'A coin is tossed twice; X = number of heads. Find the probability distribution and mean.', m=3, steps=[(r'$X:0,1,2$ with $P=\tfrac14,\tfrac12,\tfrac14$', '1½'), (r'$E(X)=0+\tfrac12+\tfrac24=1$', '1½')], ans='Mean = 1'),
],
practice=[
 (r'$P(E)=0.6,P(F)=0.3,P(E\cap F)=0.2$. Find $P(E|F)$, $P(F|E)$.', r'$\tfrac23,\ \tfrac13$'),
 (r'A die is thrown. $E$: number $>3$, $F$: even. Find $P(E|F)$.', r'$\tfrac23$'),
 (r"$A,B$ independent, $P(A)=\tfrac12,P(B)=\tfrac13$. Find $P(A'\cap B')$.", r'$\tfrac13$'),
 (r'60% students hostel, 40% day; A-grade: 30% of hostel, 20% of day. P(hostel | A-grade)?', r'$\tfrac{9}{13}$'),
 (r'$X=0,1,2,3$ with $P=\tfrac18,\tfrac38,\tfrac38,\tfrac18$. Find $E(X)$.', r'$1.5$'),
 (r'Two cards drawn without replacement. P(both kings)?', r'$\tfrac{1}{221}$'),
 (r'If $P(A|B)=P(A)$, what can you say about $A$ and $B$?', r'Independent'),
 (r'$P(X=0)=k,\ P(X=1)=2k,\ P(X=2)=3k$. Find $k$.', r'$k=\tfrac16$'),
]))

UNITS = [('I', 'Relations and Functions', '1–2', 8), ('II', 'Algebra', '3–4', 10), ('III', 'Calculus', '5–9', 35), ('IV', 'Vectors and 3D Geometry', '10–11', 14), ('V', 'Linear Programming', '12', 5), ('VI', 'Probability', '13', 8)]
