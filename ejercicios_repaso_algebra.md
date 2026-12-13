---
title: "Ejercicios de repaso — Álgebra (MPI 1)"
subtitle: "Hojas por tema, de fácil a difícil · Con soluciones al final"
lang: es
---

# Cómo usar esta hoja

- Ejercicios **nuevos** (no son los de los boletines que ya has hecho), organizados por tema y ordenados de fácil a difícil: ★ rápido · ★★ medio · ★★★ difícil.
- Mismo orden de temas que tu asignatura: **1** Sistemas · **2** Matrices y determinantes · **3** Espacios vectoriales · **4** Transformaciones lineales · **5** Autovalores y diagonalización.
- Intenta cada uno **solo con el manual-chuleta**; mira la solución al final solo después. Si no sale, ve a la sección del manual que indica el título del bloque.
- Para seguir practicando, al final de cada sección del libro (Grossman, *Álgebra lineal*, 8.ª ed.) hay conjuntos de problemas: 1.2, 1.4 · 2.4, 2.6, 2.7 · 3.1–3.3 · 5.2–5.7 · 7.3 · 8.1, 8.3, 8.4.
- Los de **cambio de base en transformaciones lineales** (4.6 a 4.9) son los que te faltaban de los boletines.

---

# Tema 1 · Sistemas lineales

**1.1 ★** Resuelve por Gauss, indicando las operaciones:
$$\begin{cases} x+y+z=6\\ 2x-y+z=3\\ x+2y-z=2\end{cases}$$

**1.2 ★** Resuelve y clasifica (SCD, SCI o SI). Si es SCI, indica cuántos parámetros hay:
$$\begin{cases} x-2y+z=1\\ 2x-4y+2z=2\\ -x+2y-z=-1\end{cases}$$

**1.3 ★★** Discute según $a$ (sin Rouché ni determinantes) y resuelve el caso general:
$$\begin{cases} x+y+z=1\\ x+ay+z=a\\ x+y+az=1\end{cases}$$

**1.4 ★★★** Discute según $k$ (sin Rouché ni determinantes):
$$\begin{cases} x+y+z=1\\ x+2y+3z=2\\ 2x+3y+kz=k+1\end{cases}$$

**1.5 ★★★** ¿Para qué valores de $k$ tiene soluciones no triviales el sistema homogéneo? En cada caso, di cuántos parámetros hay.
$$\begin{cases} x+ky+z=0\\ kx+y+z=0\\ x+y+kz=0\end{cases}$$

**1.6 ★★★** Sea $A=\begin{pmatrix}1&2&1\\2&4&3\\3&6&4\end{pmatrix}$ y $b=(b_1,b_2,b_3)^T$.
a) ¿Qué condición deben cumplir $b_1,b_2,b_3$ para que $Ax=b$ sea compatible?
b) Resuelve $Ax=b$ con $b=(1,3,4)^T$ escribiendo la solución como $x_p+x_h$.

---

# Tema 2 · Matrices y determinantes

**2.1 ★** Calcula, por Gauss–Jordan, la inversa de $A=\begin{pmatrix}1&2&0\\0&1&3\\2&5&1\end{pmatrix}$ y comprueba el resultado.

**2.2 ★** Resuelve la ecuación matricial $AX+B=C$, con
$A=\begin{pmatrix}1&2\\3&5\end{pmatrix}$, $B=\begin{pmatrix}1&0\\2&1\end{pmatrix}$, $C=\begin{pmatrix}4&3\\7&9\end{pmatrix}$.

**2.3 ★★** Para $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$: reduce $A$ a la identidad con operaciones elementales, escribe cada matriz elemental, expresa $A$ como producto de elementales y deduce $A^{-1}$.

**2.4 ★★** Calcula la factorización $A=LU$ (con $L$ de unos en la diagonal) de $A=\begin{pmatrix}2&1&1\\4&3&3\\8&7&9\end{pmatrix}$ y úsala para resolver $Ax=(4,10,24)^T$.

**2.5 ★★** Calcula la factorización $PA=LU$ de $A=\begin{pmatrix}0&2&1\\1&1&0\\2&1&3\end{pmatrix}$. Con ella, deduce $|A|$.

**2.6 ★★** Calcula, usando propiedades (sin desarrollar a lo bruto):
$$\begin{vmatrix}1&2&3&4\\2&3&4&1\\3&4&1&2\\4&1&2&3\end{vmatrix}$$

**2.7 ★★★** (Teoría) Sea $A$ una matriz cuadrada tal que $A^2=2A-I$. Demuestra que $A$ es invertible y expresa $A^{-1}$ en función de $A$.

**2.8 ★★★** Halla todas las matrices que conmutan con $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

---

# Tema 3 · Espacios vectoriales

**3.1 ★** Decide si cada conjunto es un subespacio. Si lo es, da una base y su dimensión; si no, di por qué:
a) $H=\{(x,y,z)\in\mathbb{R}^3:\ x+y-z=0,\ 2x-y=0\}$
b) $S=\{(x,y)\in\mathbb{R}^2:\ x\ge 0\}$
c) $K=\{(x,y,z)\in\mathbb{R}^3:\ x+y+z=1\}$

**3.2 ★★** Dados $v_1=(1,1,0)$, $v_2=(1,k,1)$, $v_3=(0,1,1)$, ¿para qué valores de $k$ son linealmente independientes? Si son dependientes, da una relación de dependencia.

**3.3 ★★** Sea $W=\mathrm{Gen}\{v_1,v_2,v_3,v_4\}$ con $v_1=(1,2,1,0)$, $v_2=(2,4,2,1)$, $v_3=(3,6,3,1)$, $v_4=(0,0,0,1)$. Halla una base y la dimensión de $W$, expresa los vectores sobrantes en función de la base y da las ecuaciones implícitas de $W$.

**3.4 ★★** En $\mathbb{R}^2$ sean $B_1=\{(1,1),(1,-1)\}$ y $B_2=\{(1,2),(0,1)\}$ (vectores en columnas).
a) Halla las coordenadas de $v=(3,1)$ en $B_1$ y en $B_2$.
b) Calcula $C_{B_1}^{B_2}$ y $C_{B_2}^{B_1}$.
c) Comprueba que $C_{B_1}^{B_2}\,(v)_{B_1}=(v)_{B_2}$.

**3.5 ★★★** Sea $A=\begin{pmatrix}1&2&0&1\\2&4&1&4\\1&2&1&3\end{pmatrix}$.
a) Halla bases de $\mathrm{Fil}\,A$, $\mathrm{Col}\,A$ y $N(A)$, y sus dimensiones. Comprueba el teorema del rango.
b) ¿Pertenecen $b_1=(1,3,2)$ y $b_2=(1,3,3)$ a $\mathrm{Col}\,A$? En caso afirmativo, da sus coordenadas respecto de la base que has calculado.

**3.6 ★★★** En $P_2$ (polinomios de grado $\le 2$) sea $H=\{p\in P_2:\ p(1)=0\}$.
a) Demuestra que $H$ es un subespacio, y halla una base y su dimensión.
b) ¿Pertenece $q(x)=x^2-2x+1$ a $H$? Si sí, halla sus coordenadas en la base.
c) ¿Es $\{p\in P_2:\ p(0)=1\}$ un subespacio?

**3.7 ★★★** (Teoría) Si $u,v$ son linealmente independientes, demuestra que $u+v$ y $u-v$ también lo son.

---

# Tema 4 · Transformaciones lineales

**4.1 ★** ¿Cuáles son lineales? Justifica y, en las que lo sean, escribe su matriz:
a) $T(x,y)=(x+1,\,y)$ \quad b) $T(x,y,z)=(x-y,\,2z,\,xy)$ \quad c) $T(x,y,z)=(x-y,\,2z,\,x+y+z)$

**4.2 ★** Para $T(x,y,z)=(2x-y,\ y+3z,\ x+z)$: escribe la matriz canónica, calcula $T(1,2,3)$ y decide si $T$ es inyectiva, sobreyectiva o biyectiva.

**4.3 ★★** Sea $T:\mathbb{R}^3\to\mathbb{R}^3$ con matriz canónica $A=\begin{pmatrix}1&2&1\\2&4&3\\3&6&4\end{pmatrix}$. Halla bases y dimensiones de $\ker T$ y $\mathrm{Im}\,T$, las ecuaciones implícitas de $\mathrm{Im}\,T$, y clasifica $T$.

**4.4 ★★** Sabiendo que $T:\mathbb{R}^2\to\mathbb{R}^3$ es lineal con $T(1,1)=(2,0,1)$ y $T(1,-1)=(0,2,3)$, halla su matriz canónica y calcula $T(2,0)$.

**4.5 ★★ (cambio de base)** Sea $T:\mathbb{R}^2\to\mathbb{R}^2$ con matriz canónica $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ y sea $B=\{(1,1),(1,2)\}$. Calcula la matriz $A_B$ de $T$ en la base $B$ (la misma en partida y llegada). Comprueba que $\det A_B=\det A$ y $\mathrm{tr}\,A_B=\mathrm{tr}\,A$.

**4.6 ★★ (cambio de base)** Sea $T:\mathbb{R}^3\to\mathbb{R}^2$ con matriz canónica $A=\begin{pmatrix}1&0&2\\0&1&1\end{pmatrix}$. Calcula $A_{B_1}^{B_2}$ con $B_1=\{(1,0,0),(1,1,0),(1,1,1)\}$ y $B_2=\{(1,1),(0,1)\}$. Comprueba la tercera columna calculando $T(1,1,1)$ y escribiéndolo en $B_2$.

**4.7 ★★★ (cambio de base)** Una aplicación lineal $T:\mathbb{R}^2\to\mathbb{R}^2$ tiene, respecto de $B_1=\{(1,0),(1,1)\}$ (partida) y $B_2=\{(1,1),(0,1)\}$ (llegada), la matriz $M=\begin{pmatrix}1&0\\2&1\end{pmatrix}$. Halla su matriz en las bases canónicas.

**4.8 ★★★ (cambio de base)** Sea $T:\mathbb{R}^2\to\mathbb{R}^2$ con matriz canónica $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$. Sean $B_1=\{(1,1),(1,-1)\}$, $B_2=\{(1,1),(0,1)\}$, $D_1=\{(1,1),(0,1)\}$, $D_2=\{(2,1),(1,1)\}$.
a) Calcula $A_{B_1}^{B_2}$.
b) Calcula $A_{D_1}^{D_2}$ **a partir de la anterior**, usando matrices de cambio de base.
c) Comprueba el resultado calculándolo directamente con $D_2^{-1}AD_1$.

**4.9 ★★** Sea $D:P_3\to P_2$ la derivación, $D(a_0+a_1x+a_2x^2+a_3x^3)=a_1+2a_2x+3a_3x^2$. Escribe su matriz en las bases canónicas, halla $\ker D$ e $\mathrm{Im}\,D$, y clasifícala.

---

# Tema 5 · Autovalores y diagonalización

**5.1 ★** Para $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$, ¿son autovectores $u=(1,1)$ y $w=(1,2)$? En caso afirmativo, ¿de qué autovalor?

**5.2 ★** Sin calcular determinantes, da los autovalores de:
a) $\begin{pmatrix}2&5&7\\0&-1&3\\0&0&4\end{pmatrix}$ \quad b) $\begin{pmatrix}1&2\\3&6\end{pmatrix}$ \quad c) $\begin{pmatrix}1&2&3\\1&2&3\\1&2&3\end{pmatrix}$

**5.3 ★★** Para $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$: polinomio característico, autovalores, base de cada subespacio propio y matrices $P$ y $D$ con $A=PDP^{-1}$.

**5.4 ★★** Diagonaliza $A=\begin{pmatrix}2&1&0\\0&3&0\\0&1&1\end{pmatrix}$. ¿Cuántos autovalores distintos tiene? ¿Hace falta calcular las multiplicidades geométricas?

**5.5 ★★** Estudia si $A=\begin{pmatrix}1&1&0\\0&2&0\\0&1&1\end{pmatrix}$ es diagonalizable (autovalor repetido). Si lo es, da $P$ y $D$.

**5.6 ★★** Estudia si $A=\begin{pmatrix}3&0&1\\0&2&0\\0&0&3\end{pmatrix}$ es diagonalizable y justifica.

**5.7 ★★** Para $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, calcula $A^n$ para cualquier $n$.

**5.8 ★★★** Sea $A=\begin{pmatrix}2&0&0\\a&2&0\\0&1&3\end{pmatrix}$. ¿Para qué valores de $a$ es diagonalizable? Diagonalízala en ese caso.

**5.9 ★★★** Diagonaliza **ortogonalmente** $A=\begin{pmatrix}1&2&2\\2&1&2\\2&2&1\end{pmatrix}$: halla $Q$ ortogonal y $D$ con $Q^TAQ=D$.

**5.10 ★★★** Construye una matriz $A$ de orden 2 con autovalor $1$ y autovector $(1,1)$, y autovalor $2$ y autovector $(1,-1)$. Da también su polinomio característico, $\det A$ y $\mathrm{tr}\,A$.

**5.11 ★★★** Sea $A=\begin{pmatrix}0{,}8&0{,}3\\0{,}2&0{,}7\end{pmatrix}$. Calcula $\lim_{n\to\infty}A^n$ e interpreta el resultado.

**5.12 ★★★** (Teoría)
a) Si $A^2=A$, ¿qué valores pueden tomar los autovalores de $A$?
b) Si $A^2=0$ (nilpotente), ¿qué autovalores tiene $A$? ¿Puede ser diagonalizable?
c) Si $A$ es invertible y $\lambda$ es autovalor de $A$, ¿qué autovalor de $A^{-1}$ se obtiene y con qué autovector?

---
---

# Soluciones

## Tema 1

**1.1** $(x,y,z)=(1,2,3)$ (SCD). Comprobación: $1+2+3=6$, $2-2+3=3$, $1+4-3=2$.

**1.2** Las tres ecuaciones son la misma ($F_2=2F_1$, $F_3=-F_1$). Queda $x-2y+z=1$: rango 1, 3 incógnitas → **SCI con 2 parámetros**: $x=1+2\lambda-\mu,\ y=\lambda,\ z=\mu$.

**1.3** Operaciones: $F_2\to F_2-F_1$, $F_3\to F_3-F_1$. Queda $(a-1)y=a-1$ y $(a-1)z=0$.
- $a\ne1$: **SCD**, $x=0,\ y=1,\ z=0$.
- $a=1$: las tres ecuaciones son $x+y+z=1$ → **SCI con 2 parámetros**.
- Nunca es incompatible.

**1.4** Operaciones: $F_2\to F_2-F_1$, $F_3\to F_3-2F_1$, $F_3\to F_3-F_2$. Queda
$$\left(\begin{array}{ccc|c}1&1&1&1\\0&1&2&1\\0&0&k-4&k-2\end{array}\right)$$
- $k\ne4$: tres pivotes → **SCD** ($z=\tfrac{k-2}{k-4}$, y de ahí $y$ y $x$).
- $k=4$: la última fila es $(0\ 0\ 0\ |\ 2)$, es decir, $0=2$ → **SI**.
- Nunca es SCI. (Comprobación: $|A|=k-4$.)

**1.5** El determinante es $-(k-1)^2(k+2)$.
- $k=1$: las tres ecuaciones coinciden, rango 1 → soluciones no triviales, **2 parámetros**.
- $k=-2$: rango 2 → **1 parámetro**.
- Para el resto, solo la solución trivial.

**1.6** a) Las filas cumplen $F_3=F_1+F_2$ (rango 2). La condición es **$b_3=b_1+b_2$**.
b) $b=(1,3,4)$ cumple $4=1+3$. $x+2y+z=1$, $2x+4y+3z=3$ → $z=1$, $x+2y=0$. Solución: $x=x_p+x_h=(0,0,1)+\lambda(-2,1,0)$.

## Tema 2

**2.1** $\det A=-2\ne0$.
$$A^{-1}=\begin{pmatrix}7&1&-3\\-3&-\tfrac12&\tfrac32\\1&\tfrac12&-\tfrac12\end{pmatrix}$$
Comprobación: primera fila de $A$ por las columnas de $A^{-1}$ da $(1,0,0)$.

**2.2** $X=A^{-1}(C-B)$, con $\det A=-1$, $A^{-1}=\begin{pmatrix}-5&2\\3&-1\end{pmatrix}$ y $C-B=\begin{pmatrix}3&3\\5&8\end{pmatrix}$:
$$X=\begin{pmatrix}-5&1\\4&1\end{pmatrix}$$

**2.3** $E_1:F_2\to F_2-3F_1$; $E_2:F_2\to-\tfrac12F_2$; $E_3:F_1\to F_1-2F_2$. Entonces $E_3E_2E_1A=I$, así que
$$A^{-1}=E_3E_2E_1=\begin{pmatrix}-2&1\\\tfrac32&-\tfrac12\end{pmatrix},\qquad A=E_1^{-1}E_2^{-1}E_3^{-1}$$
con $E_1^{-1}:F_2\to F_2+3F_1$, $E_2^{-1}:F_2\to-2F_2$, $E_3^{-1}:F_1\to F_1+2F_2$.

**2.4** Operaciones: $F_2\to F_2-2F_1$ ($l_{21}=2$), $F_3\to F_3-4F_1$ ($l_{31}=4$), $F_3\to F_3-3F_2$ ($l_{32}=3$).
$$L=\begin{pmatrix}1&0&0\\2&1&0\\4&3&1\end{pmatrix},\quad U=\begin{pmatrix}2&1&1\\0&1&1\\0&0&2\end{pmatrix}$$
$Ly=b$: $y=(4,2,2)$. $Ux=y$: $x=(1,1,1)$.

**2.5** Hay que intercambiar $F_1\leftrightarrow F_2$ (el primer pivote sería 0), luego $P=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}$ y
$$L=\begin{pmatrix}1&0&0\\0&1&0\\2&-\tfrac12&1\end{pmatrix},\quad U=\begin{pmatrix}1&1&0\\0&2&1\\0&0&\tfrac72\end{pmatrix}$$
$|PA|=|L||U|=7$ y $|P|=-1$, así que $|A|=-7$.

**2.6** $C_1\to C_1+C_2+C_3+C_4$ da una primera columna de 10s; se saca el factor 10. Después $F_i\to F_i-F_1$ ($i=2,3,4$) y se desarrolla por la primera columna: queda un $3\times3$ de valor 16. **Determinante = $10\cdot16=160$.**

**2.7** $A^2=2A-I\Rightarrow 2A-A^2=I\Rightarrow A(2I-A)=I$. Como $A$ y $2I-A$ son cuadradas, $2I-A$ es la inversa: $\boxed{A^{-1}=2I-A}$ (en particular $A$ es invertible).

**2.8** $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. $AX=XA$ da $c=0$ y $a=d$:
$$X=\begin{pmatrix}a&b\\0&a\end{pmatrix},\ \ a,b\in\mathbb{R}$$

## Tema 3

**3.1** a) **Sí**, es el conjunto de soluciones de un sistema homogéneo. Rango 2 en $\mathbb{R}^3$ → dimensión 1, base $\{(1,2,3)\}$.
b) **No**: $(1,0)\in S$ pero $(-1)\cdot(1,0)=(-1,0)\notin S$ (no es cerrado para el producto por escalares).
c) **No**: $(0,0,0)\notin K$.

**3.2** El determinante vale $k-2$. **LI si $k\ne2$.** Para $k=2$: $v_1-v_2+v_3=0$.

**3.3** Escalonando con los vectores en columnas, los pivotes están en $v_1$ y $v_2$:
**base $\{v_1,v_2\}$, $\dim W=2$**, con $v_3=v_1+v_2$ y $v_4=-2v_1+v_2$.
Implícitas: $-2x_1+x_2=0$ y $-x_1+x_3=0$ (equivale a $x_2=2x_1,\ x_3=x_1$): $4-2=2$ ecuaciones ✓.

**3.4** a) $(v)_{B_1}=(2,1)$, $(v)_{B_2}=(3,-5)$.
b) $C_{B_1}^{B_2}=B_2^{-1}B_1=\begin{pmatrix}1&1\\-1&-3\end{pmatrix}$, $\ C_{B_2}^{B_1}=\begin{pmatrix}\tfrac32&\tfrac12\\-\tfrac12&-\tfrac12\end{pmatrix}$ (inversa de la anterior).
c) $\begin{pmatrix}1&1\\-1&-3\end{pmatrix}\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}3\\-5\end{pmatrix}$ ✓.

**3.5** Forma escalonada: pivotes en las columnas 1 y 3, $\mathrm{rg}A=2$.
a) $\mathrm{Fil}\,A$: base $\{(1,2,0,1),(0,0,1,2)\}$, dim 2. $\mathrm{Col}\,A$: base $\{(1,2,1),(0,1,1)\}$ (columnas 1 y 3 de $A$), dim 2. $N(A)$: base $\{(-2,1,0,0),(-1,0,-2,1)\}$, dim 2. Teorema del rango: $2+2=4$ ✓.
b) $b_1=(1,3,2)\in\mathrm{Col}\,A$, con coordenadas $(1,1)$ ($b_1=c_1+c_3$). $b_2=(1,3,3)\notin\mathrm{Col}\,A$ (el sistema es incompatible: $\mathrm{rg}(A|b_2)=3$).

**3.6** a) $H$ son los $p$ con $p(1)=0$: ecuación lineal homogénea en los coeficientes, y $0\in H$, es cerrado para la suma y el producto → subespacio. $\dim P_2=3$ y hay 1 ecuación → $\dim H=2$. Base: $\{x-1,\ x^2-1\}$.
b) $q(1)=0$ → sí. $x^2-2x+1=-2(x-1)+1\cdot(x^2-1)$ → coordenadas $(-2,1)$.
c) **No**: el polinomio $0$ no cumple $p(0)=1$.

**3.7** Si $\alpha(u+v)+\beta(u-v)=0$, entonces $(\alpha+\beta)u+(\alpha-\beta)v=0$. Como $u,v$ son LI, $\alpha+\beta=0$ y $\alpha-\beta=0$, luego $\alpha=\beta=0$. Por tanto $u+v$ y $u-v$ son LI.

## Tema 4

**4.1** a) **No** ($T(0)=(1,0)\ne0$). b) **No**: $T(2u)\ne2T(u)$; por ejemplo con $u=(1,1,0)$: $T(u)=(0,0,1)$ y $T(2u)=(0,0,4)\ne(0,0,2)$. c) **Sí**, es combinación lineal de las variables:
$$A=\begin{pmatrix}1&-1&0\\0&0&2\\1&1&1\end{pmatrix}$$

**4.2** $A=\begin{pmatrix}2&-1&0\\0&1&3\\1&0&1\end{pmatrix}$, $\ T(1,2,3)=(0,11,4)$. $|A|=-1\ne0$ → **biyectiva** (automorfismo).

**4.3** $\mathrm{rg}A=2$. $\ker T$: base $\{(-2,1,0)\}$, dim 1. $\mathrm{Im}\,T$: base $\{(1,2,3),(1,3,4)\}$, dim 2, ecuación $x+y-z=0$. **Ni inyectiva ni sobreyectiva.**

**4.4** $T(e_1)=\tfrac12[T(1,1)+T(1,-1)]=(1,1,2)$ y $T(e_2)=\tfrac12[T(1,1)-T(1,-1)]=(1,-1,-1)$:
$$A=\begin{pmatrix}1&1\\1&-1\\2&-1\end{pmatrix},\qquad T(2,0)=2\,T(e_1)=(2,2,4)$$

**4.5** $A_B=B^{-1}AB$ con $B=\begin{pmatrix}1&1\\1&2\end{pmatrix}$:
$$A_B=\begin{pmatrix}-1&-1\\4&6\end{pmatrix}$$
Comprobación: $\det=-6+4=-2=\det A$; $\mathrm{tr}=5=\mathrm{tr}\,A$ (son matrices semejantes).

**4.6** $A_{B_1}^{B_2}=B_2^{-1}AB_1$:
$$A_{B_1}^{B_2}=\begin{pmatrix}1&1&3\\-1&0&-1\end{pmatrix}$$
Tercera columna: $T(1,1,1)=(3,2)=3(1,1)-1(0,1)$ → $(3,-1)$ ✓.

**4.7** $A=B_2\,M\,B_1^{-1}$:
$$A=\begin{pmatrix}1&-1\\3&-2\end{pmatrix}$$
Comprobación: $T(1,0)=M$ col. 1 en $B_2$ $=1(1,1)+2(0,1)=(1,3)$, que es la primera columna de $A$ ✓.

**4.8** a) $A_{B_1}^{B_2}=B_2^{-1}AB_1=\begin{pmatrix}3&-1\\4&0\end{pmatrix}$.
b) $A_{D_1}^{D_2}=C_{B_2}^{D_2}\cdot A_{B_1}^{B_2}\cdot C_{D_1}^{B_1}$, con $C_{B_2}^{D_2}=D_2^{-1}B_2$ y $C_{D_1}^{B_1}=B_1^{-1}D_1$ (la matriz de partida a la derecha y la de llegada a la izquierda):
$$A_{D_1}^{D_2}=\begin{pmatrix}-4&-2\\11&6\end{pmatrix}$$
c) $D_2^{-1}AD_1$ da el mismo resultado ✓.

**4.9** $D=\begin{pmatrix}0&1&0&0\\0&0&2&0\\0&0&0&3\end{pmatrix}$. $\ker D$ = polinomios constantes, base $\{1\}$, dim 1. $\mathrm{rg}D=3$, así que $\mathrm{Im}\,D=P_2$: **sobreyectiva, no inyectiva**.

## Tema 5

**5.1** $Au=(3,3)=3u$ → **sí, autovector de $\lambda=3$**. $Aw=(5,4)$ no es múltiplo de $w$ → **no**.

**5.2** a) Triangular: $\lambda=2,\,-1,\,4$. b) Filas proporcionales (rango 1): $\lambda=0$ y $\lambda=\mathrm{tr}=7$. c) Rango 1: $\lambda=0$ (doble) y $\lambda=\mathrm{tr}=6$.

**5.3** $p(\lambda)=\lambda^2-7\lambda+10$ → $\lambda_1=2$, $\lambda_2=5$.
$E_2=\mathrm{Gen}\{(-1,2)\}$, $E_5=\mathrm{Gen}\{(1,1)\}$.
$$P=\begin{pmatrix}-1&1\\2&1\end{pmatrix},\quad D=\begin{pmatrix}2&0\\0&5\end{pmatrix}$$
Comprobación: $\mathrm{tr}=7=2+5$, $|A|=10=2\cdot5$.

**5.4** $p(\lambda)=-(\lambda-1)(\lambda-2)(\lambda-3)$: **tres autovalores distintos → diagonalizable sin mirar más**.
$E_1=\mathrm{Gen}\{(0,0,1)\}$, $E_2=\mathrm{Gen}\{(1,0,0)\}$, $E_3=\mathrm{Gen}\{(2,2,1)\}$.
$$P=\begin{pmatrix}0&1&2\\0&0&2\\1&0&1\end{pmatrix},\quad D=\mathrm{diag}(1,2,3)$$

**5.5** $p(\lambda)=(\lambda-1)^2(\lambda-2)$. Para $\lambda=1$: $\mathrm{rg}(A-I)=1$, luego $m_g=3-1=2=m_a$ ✓. $E_1=\mathrm{Gen}\{(1,0,0),(0,0,1)\}$, $E_2=\mathrm{Gen}\{(1,1,1)\}$. **Diagonalizable**:
$$P=\begin{pmatrix}1&0&1\\0&0&1\\0&1&1\end{pmatrix},\quad D=\mathrm{diag}(1,1,2)$$

**5.6** $p(\lambda)=(\lambda-3)^2(\lambda-2)$. Para $\lambda=3$: $\mathrm{rg}(A-3I)=2$, luego $m_g=1<m_a=2$. **No es diagonalizable.** ($E_3=\mathrm{Gen}\{(1,0,0)\}$.)

**5.7** $\lambda=1$ con $(-1,1)$ y $\lambda=3$ con $(1,1)$. $A=PDP^{-1}$ → $A^n=PD^nP^{-1}$:
$$A^n=\frac12\begin{pmatrix}3^n+1&3^n-1\\3^n-1&3^n+1\end{pmatrix}$$
Comprobación con $n=1$: da $A$.

**5.8** $p(\lambda)=(\lambda-2)^2(\lambda-3)$. $\lambda=2$ es doble: $A-2I=\begin{pmatrix}0&0&0\\a&0&0\\0&1&1\end{pmatrix}$.
- $a=0$: rango 1 → $m_g=2$ → **diagonalizable**.
- $a\ne0$: rango 2 → $m_g=1<2$ → no.

Para $a=0$: $E_2=\mathrm{Gen}\{(1,0,0),(0,-1,1)\}$, $E_3=\mathrm{Gen}\{(0,0,1)\}$, $D=\mathrm{diag}(2,2,3)$.

**5.9** $p(\lambda)=-(\lambda-5)(\lambda+1)^2$. $E_5=\mathrm{Gen}\{(1,1,1)\}$, $E_{-1}=\mathrm{Gen}\{(-1,1,0),(-1,0,1)\}$ (no son ortogonales). Gram–Schmidt en $E_{-1}$: $u_1=(-1,1,0)$, $u_2=(-1,0,1)-\tfrac12(-1,1,0)=(-\tfrac12,-\tfrac12,1)\propto(-1,-1,2)$. Normalizando:
$$Q=\begin{pmatrix}\tfrac1{\sqrt3}&-\tfrac1{\sqrt2}&-\tfrac1{\sqrt6}\\\tfrac1{\sqrt3}&\tfrac1{\sqrt2}&-\tfrac1{\sqrt6}\\\tfrac1{\sqrt3}&0&\tfrac2{\sqrt6}\end{pmatrix},\quad D=\mathrm{diag}(5,-1,-1)$$
Los vectores de autovalores distintos ya son ortogonales: $(1,1,1)\cdot(-1,-1,2)=0$.

**5.10** $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $D=\mathrm{diag}(1,2)$:
$$A=PDP^{-1}=\begin{pmatrix}\tfrac32&-\tfrac12\\-\tfrac12&\tfrac32\end{pmatrix}$$
$p(\lambda)=(1-\lambda)(2-\lambda)=\lambda^2-3\lambda+2$, $\det A=2$, $\mathrm{tr}\,A=3$.

**5.11** Autovalores: $\lambda=1$ con $(3,2)$ y $\lambda=\tfrac12$ con $(-1,1)$. Cuando $n\to\infty$, $(\tfrac12)^n\to0$ y $1^n=1$:
$$\lim_{n\to\infty}A^n=\begin{pmatrix}\tfrac35&\tfrac35\\\tfrac25&\tfrac25\end{pmatrix}$$
Interpretación: es una matriz de probabilidad (columnas suman 1). Se parte de cualquier estado inicial y el sistema tiende a $(0{,}6;\ 0{,}4)$, que es el estado estacionario: el autovector de $\lambda=1$ con suma 1.

**5.12** a) $Av=\lambda v\Rightarrow A^2v=\lambda^2v$ y también $=Av=\lambda v$, luego $\lambda^2=\lambda$: **$\lambda\in\{0,1\}$**.
b) $\lambda^2=0\Rightarrow$ **$\lambda=0$ es el único autovalor**. Si fuera diagonalizable, $A=PDP^{-1}$ con $D=0$, y $A=0$. Así que **solo es diagonalizable si $A=0$**.
c) $Av=\lambda v$ con $\lambda\ne0$ (invertible) $\Rightarrow v=\lambda A^{-1}v\Rightarrow A^{-1}v=\tfrac1\lambda v$. Autovalor **$\tfrac1\lambda$**, con **el mismo autovector $v$**.
