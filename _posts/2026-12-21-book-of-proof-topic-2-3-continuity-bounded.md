---
title: 유계와 연속, 옮기고 부정하기 (Book of Proof 2장 주제 노트 3)
description: 유계와 연속의 정의를 기호로 옮기고 부정문을 만드는 과정을 한 단계씩 적었다.
date: 2026-12-21 13:43:00 +0900
categories: [수학 공부, Book of Proof]
tags: [Book of Proof, 논리, 연속, 유계]
math_note: true
---

Richard Hammack의 [Book of Proof](https://richardhammack.github.io/BookOfProof/) 2장(논리)을 읽다가 궁금했던 것을 정리한 노트다. 2.7절처럼 점이 있는 번호는 원서의 절, 3절처럼 점이 없는 번호는 이 글의 절을 가리킨다.
{: .mn-lead }

<div class="mn-box mn-prop" markdown="1">

궁금한 점
{: .mn-cap }

유계의 정의와 연속의 정의를 기호 논리로 옮기고, 그 부정문을 쓰려면 어떻게 해야 할까?

</div>

답만 먼저 모아 두면 이렇다.

<div class="mn-box mn-plain mn-ledger" markdown="1">

함수 $$f:A\to\mathbb{R}$$ <span class="mn-nb">($$A\subseteq\mathbb{R}$$</span>⁠, $$c\in A$$⁠)
{: .mn-cap }

| 유계 | $$\class{mn-coral}{\exists} M\in\mathbb{R},\ \class{mn-accent}{\forall} x\in A,\ \lvert f(x)\rvert \le M$$ |
| <span class="mn-mut">부정</span> | $$\class{mn-accent}{\forall} M\in\mathbb{R},\ \class{mn-coral}{\exists} x\in A,\ \lvert f(x)\rvert >M$$ |
| $$c$$⁠에서 연속 | $$\class{mn-accent}{\forall}\varepsilon>0,\ \class{mn-coral}{\exists}\delta>0,\ \class{mn-accent}{\forall} x\in A,\ \bigl(\lvert x-c\rvert <\delta\ \Rightarrow\ \lvert f(x)-f(c)\rvert <\varepsilon\bigr)$$ |
| <span class="mn-mut">부정</span> | $$\class{mn-coral}{\exists}\varepsilon>0,\ \class{mn-accent}{\forall}\delta>0,\ \class{mn-coral}{\exists} x\in A,\ \bigl(\lvert x-c\rvert <\delta\ \land\ \lvert f(x)-f(c)\rvert \ge\varepsilon\bigr)$$ |

</div>

부정은 왼쪽부터 하나씩 기계적으로 하면 된다. $$\class{mn-accent}{\forall}$$⁠과 $$\class{mn-coral}{\exists}$$⁠를 맞바꾸고, 맨 안쪽의 명제를 부정한다. 어디에서 고르는지<span class="mn-nb">($$x\in A$$</span>⁠, $$\varepsilon>0$$⁠)는 건드리지 않는다.

## 1. 옮기는 순서 {#s1}

1. 글자마다 어느 집합의 원소인지 정한다. $$x$$⁠는 $$A$$⁠의 원소인가 실수인가? $$\varepsilon$$⁠은 양수인가?
1. 무엇이 먼저 정해지는지 본다. 나중에 정해지는 것은 먼저 정해진 것에 따라 달라져도 된다. 양화사도 이 순서대로 쓴다.
1. 맨 안쪽에 들어갈 부등식이나 조건문을 적는다.
1. 숨은 $$\class{mn-accent}{\forall}$$⁠을 찾는다. 양화사 없이 떠 있는 글자가 있으면 그 앞에 $$\class{mn-accent}{\forall}$$⁠이 숨어 있다(2.8절).

## 2. 유계 {#s2}

### 말로 쓰기 {#s2-1}

함수 $$f$$⁠가 유계라는 것은 $$f$$⁠의 값이 모두 어떤 정해진 한계 안에 든다는 뜻이다.

실수 $$M$$⁠이 있어서, 모든 $$x\in A$$⁠에 대해 $$\lvert f(x)\rvert \le M$$⁠이다.
{: .mn-say }

흔히 “모든 $$x\in A$$⁠에 대해 $$\lvert f(x)\rvert \le M$$⁠인 실수 $$M$$⁠이 있다”라고도 쓰는데, 이렇게 쓰면 $$M$$⁠이 $$x$$⁠마다 달라도 되는 것처럼 읽힐 수 있다([주제 노트 5의 3절](/posts/book-of-proof-topic-2-5-literacy/#s3)).

### 기호로 쓰기 {#s2-2}

한계 $$M$$⁠을 먼저 하나 정하고, 그 $$M$$⁠이 모든 $$x$$⁠에 통해야 한다. 그래서 $$\class{mn-coral}{\exists} M$$⁠이 앞에 온다.

$$
\class{mn-coral}{\exists} M\in\mathbb{R},\ \class{mn-accent}{\forall} x\in A,\ \lvert f(x)\rvert \le M
$$

순서를 뒤집은 $$\class{mn-accent}{\forall} x\in A,\ \class{mn-coral}{\exists} M\in\mathbb{R},\ \lvert f(x)\rvert \le M$$⁠은 $$x$$⁠마다 다른 $$M$$⁠을 써도 된다는 말이다. $$M=\lvert f(x)\rvert$$⁠로 두면 되니 어떤 함수든 만족하고, 그러면 아무 의미가 없는 문장이 된다.

### 부정 {#s2-3}

2.10절의 식 (2.8)과 (2.9)를 왼쪽부터 한 번씩 쓴다.

$$
\begin{aligned}&{}\mathord{\sim\mkern3mu}\bigl(\class{mn-coral}{\exists} M\in\mathbb{R},\ \class{mn-accent}{\forall} x\in A,\ \lvert f(x)\rvert \le M\bigr)\\ =\ &\class{mn-accent}{\forall} M\in\mathbb{R},\ {}\mathord{\sim\mkern3mu}\bigl(\class{mn-accent}{\forall} x\in A,\ \lvert f(x)\rvert \le M\bigr)\\ =\ &\class{mn-accent}{\forall} M\in\mathbb{R},\ \class{mn-coral}{\exists} x\in A,\ {}\mathord{\sim\mkern3mu}\bigl(\lvert f(x)\rvert \le M\bigr)\\ =\ &\class{mn-accent}{\forall} M\in\mathbb{R},\ \class{mn-coral}{\exists} x\in A,\ \lvert f(x)\rvert >M\end{aligned}
$$

**유계가 아니다:** 어떤 한계 $$M$$⁠을 가져와도 그것을 넘는 $$x$$⁠가 있다.
{: .mn-say }

### 부정문으로 증명하기 {#s2-4}

$$f:\mathbb{R}\to\mathbb{R}$$⁠, $$f(x)=x^2$$⁠은 유계가 아니다. 부정문을 보면 무엇을 해야 하는지 알 수 있다. 어떤 $$M$$⁠이 주어지든 그에 맞는 $$x$$⁠를 찾아 주면 된다.

**증명.** $$M\in\mathbb{R}$$⁠을 임의로 잡자. $$x=\lvert M\rvert +1$$⁠이라 하자. $$x\ge1$$⁠이므로 $$x^2\ge x$$⁠이다. 따라서 $$\lvert f(x)\rvert =x^2\ge\lvert M\rvert +1>M$$⁠이다. <span class="mn-qed">■</span>

## 3. 연속 {#s3}

### 말로 쓰기 {#s3-1}

2.9절 연습문제 5번이 바로 이 정의다. 글자만 맞추어 다시 쓰면 이렇다.

모든 양수 $$\varepsilon$$⁠에 대해, $$\lvert x-c\rvert <\delta$$⁠이면 $$\lvert f(x)-f(c)\rvert <\varepsilon$$⁠이 되는 양수 $$\delta$$⁠가 있다.
{: .mn-say }

### 나누어 옮기기 {#s3-2}

| 문장의 조각 | 기호 | 뜻 |
| --- | --- | --- |
| 모든 양수 $$\varepsilon$$⁠에 대해 | $$\class{mn-accent}{\forall}\varepsilon>0$$ | 얼마나 가까워야 하는지 정해 준다. |
| 양수 $$\delta$$⁠가 있다 | $$\class{mn-coral}{\exists}\delta>0$$ | $$\varepsilon$$⁠을 보고 고른다. 문장에서는 맨 끝에 있다. |
| <span class="mn-mut">(적혀 있지 않다)</span> | $$\class{mn-accent}{\forall} x\in A$$ | 숨은 $$\class{mn-accent}{\forall}$$⁠. $$x$$⁠에 양화사가 없었다. |
| $$\lvert x-c\rvert <\delta$$⁠이면 $$\lvert f(x)-f(c)\rvert <\varepsilon$$ | $$\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon$$ | $$x$$⁠가 $$c$$⁠에 가까우면 값도 가깝다. |

$$
\class{mn-accent}{\forall}\varepsilon>0,\ \class{mn-coral}{\exists}\delta>0,\ \class{mn-accent}{\forall} x\in A,\ \bigl(\lvert x-c\rvert <\delta\ \Rightarrow\ \lvert f(x)-f(c)\rvert <\varepsilon\bigr)
$$

$$\delta$$⁠는 $$\varepsilon$$ 뒤에 있으니 $$\varepsilon$$⁠에 따라 달라져도 된다. 하지만 $$x$$ 앞에 있으니 $$x$$⁠에 따라 달라지면 안 된다.

13장의 정의 13.3은 $$\lim_{x\to c}f(x)=f(c)$$⁠로 쓴다. $$c$$ 가까이의 모든 $$x$$⁠에서 $$f$$⁠가 정의되어 있으면 위의 식과 같은 뜻이다. 극한의 $$0<\lvert x-c\rvert$$⁠가 여기 없는 것은 $$x=c$$⁠일 때 $$\lvert f(c)-f(c)\rvert =0<\varepsilon$$⁠이라 저절로 맞기 때문이다. 정의역의 끝점에서는 둘이 갈릴 수 있다.
{: .mn-note }

## 4. 연속의 부정 {#s4}

이번에는 양화사 셋을 지나 조건문까지 부정해야 한다. 마지막 단계에서 식 (2.10), 즉 $${}\mathord{\sim\mkern3mu}(P\Rightarrow Q)=P\land{}\mathord{\sim\mkern3mu} Q$$⁠를 쓴다.

$$
\begin{aligned}&{}\mathord{\sim\mkern3mu}\bigl(\class{mn-accent}{\forall}\varepsilon>0,\ \class{mn-coral}{\exists}\delta>0,\ \class{mn-accent}{\forall} x\in A,\ (\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon)\bigr)\\ =\ &\class{mn-coral}{\exists}\varepsilon>0,\ {}\mathord{\sim\mkern3mu}\bigl(\class{mn-coral}{\exists}\delta>0,\ \class{mn-accent}{\forall} x\in A,\ (\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon)\bigr)\\ =\ &\class{mn-coral}{\exists}\varepsilon>0,\ \class{mn-accent}{\forall}\delta>0,\ {}\mathord{\sim\mkern3mu}\bigl(\class{mn-accent}{\forall} x\in A,\ (\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon)\bigr)\\ =\ &\class{mn-coral}{\exists}\varepsilon>0,\ \class{mn-accent}{\forall}\delta>0,\ \class{mn-coral}{\exists} x\in A,\ {}\mathord{\sim\mkern3mu}\bigl(\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon\bigr)\\ =\ &\class{mn-coral}{\exists}\varepsilon>0,\ \class{mn-accent}{\forall}\delta>0,\ \class{mn-coral}{\exists} x\in A,\ \bigl(\lvert x-c\rvert <\delta\ \land\ \lvert f(x)-f(c)\rvert \ge\varepsilon\bigr)\end{aligned}
$$

**$$c$$⁠에서 연속이 아니다:** 어떤 양수 $$\varepsilon$$⁠이 있어서, $$\delta$$⁠를 아무리 작게 잡아도 $$c$$⁠에 $$\delta$$⁠보다 가까우면서 값은 $$\varepsilon$$ 이상 떨어진 $$x$$⁠가 있다.
{: .mn-say }

<div class="mn-fig">
<div class="mn-pair">
<div>
<svg class="mn-small" viewBox="0 0 270 186" role="img" aria-label="연속인 그래프. c에서 δ보다 가까운 칸 안에서 그래프가 f(c)에서 ε만큼의 띠를 벗어나지 않는다.">
<rect class="band" x="50" y="64" width="192" height="48"/><rect class="deep" x="116" y="64" width="48" height="48"/>
<path class="arr dashed" d="M50,112H242M50,64H242"/>
<path class="axis" d="M50,160H252m-6,-4l6,4l-6,4M50,160V8m-4,6l4,-6l4,6"/>
<path class="dash strong" d="M116,160V112M164,160V112"/>
<path class="curve" d="M68,113.9Q140,105.3 212,27.5"/><circle class="ink" cx="140" cy="88" r="4.5"/>
<text x="140" y="178"><tspan class="it">c</tspan></text><text class="end" x="44" y="93"><tspan class="it">f</tspan>(<tspan class="it">c</tspan>)</text>
<path class="arr" d="M227,88V64m-3,5l3,-5l3,5M224,83l3,5l3,-5"/><text class="blue lft" x="234" y="81"><tspan class="it">ε</tspan></text>
<path class="hot thin" d="M140,148H164m-5,-3l5,3l-5,3M145,145l-5,3l5,3"/><text class="org" x="152" y="142"><tspan class="it">δ</tspan></text>
</svg>
<p><b>연속</b> 짙은 칸 안에서 띠를 벗어나지 않는다.</p>
</div>
<div>
<svg class="mn-small" viewBox="0 0 270 186" role="img" aria-label="c에서 끊어진 그래프. c의 왼쪽은 아무리 가까워도 그래프가 띠 밖에 있다.">
<rect class="band" x="50" y="40" width="192" height="48"/><rect class="deep" x="116" y="40" width="48" height="48"/>
<path class="arr dashed" d="M50,88H242M50,40H242"/>
<path class="axis" d="M50,160H252m-6,-4l6,4l-6,4M50,160V8m-4,6l4,-6l4,6"/>
<path class="dash strong" d="M116,160V88M164,160V88"/>
<path class="curve" d="M68,124H140M140,64H218"/><path class="hot" d="M116,124H135"/><circle class="off" cx="140" cy="124" r="4.5"/><circle class="ink" cx="140" cy="64" r="4.5"/>
<text x="140" y="178"><tspan class="it">c</tspan></text><text class="end" x="44" y="69"><tspan class="it">f</tspan>(<tspan class="it">c</tspan>)</text>
<path class="arr" d="M227,64V40m-3,5l3,-5l3,5M224,59l3,5l3,-5"/><text class="blue lft" x="234" y="57"><tspan class="it">ε</tspan></text>
<path class="hot thin" d="M140,148H164m-5,-3l5,3l-5,3M145,145l-5,3l5,3"/><text class="org" x="152" y="142"><tspan class="it">δ</tspan></text>
</svg>
<p><b>불연속</b> \(\delta\)를 줄여도 주황 부분이 남는다.</p>
</div>
</div>
</div>

### 자주 틀리는 부분 {#s4-1}

| 틀린 부정 | 이유 |
| --- | --- |
| $$\class{mn-accent}{\forall}\varepsilon>0$$⁠을 $$\class{mn-coral}{\exists}\varepsilon\le0$$⁠으로 | $$\class{mn-accent}{\forall}\varepsilon>0,\ P(\varepsilon)$$⁠은 $$\class{mn-accent}{\forall}\varepsilon\in\mathbb{R},\ (\varepsilon>0\Rightarrow P(\varepsilon))$$⁠이다. 부정하면 $$\class{mn-coral}{\exists}\varepsilon\in\mathbb{R},\ (\varepsilon>0\land{}\mathord{\sim\mkern3mu} P(\varepsilon))$$⁠이다. $$\varepsilon>0$$⁠은 그대로 남는다. |
| $$\lvert x-c\rvert <\delta\ \Rightarrow\ \lvert f(x)-f(c)\rvert \ge\varepsilon$$ | 가까운데도 멀다는 말이므로 화살표가 아니라 $$\land$$⁠를 써야 한다. |
| $$\lvert f(x)-f(c)\rvert <\varepsilon$$⁠을 $$\lvert f(x)-f(c)\rvert >\varepsilon$$⁠으로 | 두 값이 같은 경우가 빠졌다. $$<$$⁠의 부정은 $$\ge$$⁠이다. |

## 5. 정의를 쓰는 법: 누가 고르는가 {#s5}

기호로 옮겨 놓으면 증명에서 할 일이 순서대로 보인다. $$\class{mn-accent}{\forall}$$⁠이 붙은 것은 *상대가* 고르고, $$\class{mn-coral}{\exists}$$⁠가 붙은 것은 *내가* 고른다고 생각하면 된다. 부정하면 둘의 역할이 바뀐다.

<span class="mn-st">명제</span> $$f(x)=3x+1$$⁠은 모든 $$c\in\mathbb{R}$$⁠에서 연속이다.

**증명.** $$\varepsilon>0$$⁠을 임의로 잡자. <span class="mn-ref">$$\class{mn-accent}{\forall}\varepsilon>0$$: 받는다</span>

$$\delta=\frac\varepsilon3$$⁠이라 하자. $$\delta>0$$⁠이다. <span class="mn-ref">$$\class{mn-coral}{\exists}\delta>0$$: 내놓는다</span>

$$x\in\mathbb{R}$$⁠을 임의로 잡고 $$\lvert x-c\rvert <\delta$$⁠라고 가정하자. <span class="mn-ref">$$\class{mn-accent}{\forall} x$$⁠와 조건문의 앞</span>

그러면 $$\lvert f(x)-f(c)\rvert =3\lvert x-c\rvert <3\delta=\varepsilon$$⁠이다. <span class="mn-qed">■</span>

<span class="mn-st">명제</span> $$x<0$$⁠이면 $$f(x)=0$$⁠, $$x\ge0$$⁠이면 $$f(x)=1$$⁠인 함수 $$f:\mathbb{R}\to\mathbb{R}$$⁠은 $$0$$⁠에서 연속이 아니다.

**증명.** $$\varepsilon=\frac12$$⁠이라 하자. <span class="mn-ref">$$\class{mn-coral}{\exists}\varepsilon>0$$: 내놓는다</span>

$$\delta>0$$⁠을 임의로 잡자. <span class="mn-ref">$$\class{mn-accent}{\forall}\delta>0$$: 받는다</span>

$$x=-\frac\delta2$$⁠라 하자. <span class="mn-ref">$$\class{mn-coral}{\exists} x$$: 내놓는다</span>

그러면 $$\lvert x-0\rvert =\frac\delta2<\delta$$⁠이고 $$\lvert f(x)-f(0)\rvert =\lvert 0-1\rvert =1\ge\frac12$$⁠이다. <span class="mn-ref">확인</span> <span class="mn-qed">■</span>

## 6. 순서를 바꾸면 균등연속 {#s6}

$$A$$⁠의 *모든* 점에서 연속이라고 하려면 앞에 $$\class{mn-accent}{\forall} c\in A$$⁠를 붙인다. 이 $$\class{mn-accent}{\forall} c$$⁠를 $$\class{mn-coral}{\exists}\delta$$ 뒤로 옮기면 다른 성질이 된다. $$c$$⁠마다 다른 $$\delta$$⁠를 쓰지 못하고 하나만으로 모든 점에서 통해야 하기 때문이다. 이것을 **균등연속**(uniformly continuous)이라 한다.

<div class="mn-box mn-plain mn-ledger" markdown="1">

| **연속** | $$\class{mn-coral}{\boldsymbol{\forall c\in A}},\ \forall\varepsilon>0,\ \exists\delta>0,\ \forall x\in A,\ (\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon)$$ |
| <span class="mn-mut">부정</span> | $$\exists c\in A,\ \exists\varepsilon>0,\ \forall\delta>0,\ \exists x\in A,\ (\lvert x-c\rvert <\delta\land\lvert f(x)-f(c)\rvert \ge\varepsilon)$$ |
| **균등연속** | $$\forall\varepsilon>0,\ \exists\delta>0,\ \class{mn-coral}{\boldsymbol{\forall c\in A}},\ \forall x\in A,\ (\lvert x-c\rvert <\delta\Rightarrow\lvert f(x)-f(c)\rvert <\varepsilon)$$ |
| <span class="mn-mut">부정</span> | $$\exists\varepsilon>0,\ \forall\delta>0,\ \exists c\in A,\ \exists x\in A,\ (\lvert x-c\rvert <\delta\land\lvert f(x)-f(c)\rvert \ge\varepsilon)$$ |

</div>

$$f(x)=x^2$$⁠은 $$\mathbb{R}$$⁠의 모든 점에서 연속이지만 균등연속은 아니다. 부정문대로 해 보면, $$\varepsilon=1$$⁠을 내놓고, $$\delta$$⁠를 받고, $$c=\frac1\delta$$⁠과 $$x=c+\frac\delta2$$⁠를 내놓는다. $$\lvert x-c\rvert =\frac\delta2<\delta$$⁠인데 $$\lvert x^2-c^2\rvert =c\delta+\frac{\delta^2}4=1+\frac{\delta^2}4\ge1$$⁠이다.

## 7. 스스로 해 보기 {#s7}

다음을 기호로 옮기고 부정해 보자.

1. 집합 $$S\subseteq\mathbb{R}$$⁠은 위로 유계이다. (실수 $$M$$⁠이 있어서, 모든 $$s\in S$$⁠에 대해 $$s\le M$$⁠이다.)
1. 함수 $$f:\mathbb{R}\to\mathbb{R}$$⁠은 증가한다. <span class="mn-nb">($$x<y$$</span>⁠이면 $$f(x)<f(y)$$⁠이다.)
1. 수열 $$a_1,a_2,a_3,\dots$$⁠은 $$L$$⁠로 수렴한다. (모든 양수 $$\varepsilon$$⁠에 대해, $$n>N$$⁠이면 $$\lvert a_n-L\rvert <\varepsilon$$⁠이 되는 $$N\in\mathbb{N}$$⁠이 있다.)
{: .mn-alpha }

<div class="mn-ans" markdown="1">

**답.** 앞이 옮긴 것, 뒤가 부정이다.

1. $$\exists M\in\mathbb{R},\ \forall s\in S,\ s\le M$$⁠. &emsp; 부정: $$\forall M\in\mathbb{R},\ \exists s\in S,\ s>M$$⁠.
1. $$\forall x,y\in\mathbb{R},\ (x<y\Rightarrow f(x)<f(y))$$⁠. &emsp; 부정: $$\exists x,y\in\mathbb{R},\ (x<y\land f(x)\ge f(y))$$⁠. “감소한다”로 쓰면 안 된다. 한 군데만 어긋나도 된다.
1. $$\forall\varepsilon>0,\ \exists N\in\mathbb{N},\ \forall n\in\mathbb{N},\ (n>N\Rightarrow\lvert a_n-L\rvert <\varepsilon)$$⁠. <br> 부정: $$\exists\varepsilon>0,\ \forall N\in\mathbb{N},\ \exists n\in\mathbb{N},\ (n>N\land\lvert a_n-L\rvert \ge\varepsilon)$$⁠.
{: .mn-alpha }

</div>

**2장 주제 노트 다섯 편**

1. [화살표 ⇒에 대한 고찰](/posts/book-of-proof-topic-2-1-arrow/)
1. [진리표와 증명방법](/posts/book-of-proof-topic-2-2-table-and-proof/)
1. **유계와 연속, 옮기고 부정하기 (이 글)**
1. [긍정, 부정, 소거로 증명하기](/posts/book-of-proof-topic-2-4-inference/)
1. [결국 “문해력” 문제](/posts/book-of-proof-topic-2-5-literacy/)

연속의 정의는 Richard Hammack, [Book of Proof](https://richardhammack.github.io/BookOfProof/) 3판(2018) 59쪽, 2.9절 연습문제 5번을 글자만 바꾸어 적은 것이다. 원서는 CC BY-NC-ND 4.0으로 공개되어 있다.
{: .mn-source }
