---
title: 진리표와 증명방법 (Book of Proof 2장 주제 노트 2)
description: 진리표는 구조이고 증명방법은 그 구조의 성질일까? 참과 거짓 사이에 값을 하나 더 넣어 보면서 따져 보았다.
date: 2026-12-21 13:42:00 +0900
categories: [수학 공부, Book of Proof]
tags: [Book of Proof, 논리, 증명]
math_note: true
---

Richard Hammack의 [Book of Proof](https://richardhammack.github.io/BookOfProof/) 2장(논리)을 읽다가 궁금했던 것을 정리한 노트다. 2.5절처럼 점이 있는 번호는 원서의 절, 6절처럼 점이 없는 번호는 이 글의 절을 가리킨다.
{: .mn-lead }

<div class="mn-box mn-prop" markdown="1">

궁금한 점
{: .mn-cap }

명제에 대한 진리표는 구조를 만든 것이고, 증명방법은 그에 대한 성질들이라고 해도 될까?

</div>

앞부분은 맞고, 뒷부분은 조금 고쳐야 맞는다. 진리표는 정해서 얹은 **구조**다. 그 구조를 따져서 확인한 것이 **성질**이고, 대우의 동치나 긍정 논법이 여기에 들어간다. 증명방법은 성질 자체라기보다 그 성질 덕분에 할 수 있는 **행동**에 가깝다. 그리고 진리표에서 나오지 않는 증명방법도 있다([6절](#s6)).

<div class="mn-fig">
<div class="mn-flow">
<div><p class="lay sky"><b>구조</b><br><small>진리표</small></p><p>정한다</p><p>\(P\Rightarrow Q\)의 네 줄</p></div>
<p class="to">→</p>
<div><p class="lay peach"><b>성질</b><br><small>동치, 추론 규칙</small></p><p>표로 확인한다</p><p>\(P\Rightarrow Q={}\mathord{\sim\mkern3mu}Q\Rightarrow{}\mathord{\sim\mkern3mu}P\)</p></div>
<p class="to">→</p>
<div><p class="lay butter"><b>방법</b><br><small>증명의 틀</small></p><p>따라 한다</p><p>“\(\mathord{\sim\mkern3mu}Q\)라고 가정하자”</p></div>
</div>
</div>

## 1. 진리표는 왜 구조인가 {#s1}

값이 둘뿐인 집합 $$\{T,F\}$$⁠를 놓자. $$\land$$⁠, $$\lor$$⁠, $$\Rightarrow$$⁠, $$\Leftrightarrow$$⁠는 두 값을 받아 한 값을 내고, $$\sim$$⁠는 한 값을 받아 한 값을 낸다. 정수에 덧셈과 곱셈을 얹듯이, 진리표는 $$\{T,F\}$$⁠에 연산을 얹은 것이다. 말하자면 이 연산들의 구구단이다.

| | 정수 | 명제의 값 |
| --- | --- | --- |
| 집합 | $$\mathbb{Z}$$ | $$\{T,F\}$$ |
| 얹은 구조 | $$+$$⁠, $$\cdot$$ | $$\land$$⁠, $$\lor$$⁠, $$\sim$$⁠, $$\Rightarrow$$⁠, $$\Leftrightarrow$$ |
| 따져서 안 성질 | $$a(b+c)=ab+ac$$ | $$P\land(Q\lor R)=(P\land Q)\lor(P\land R)$$ |
| 확인하는 법 | 증명한다. 정수는 끝이 없다. | 모든 줄을 본다. 줄이 유한하다. |

그래서 <span class="mn-nb">“$$P\Rightarrow Q$$</span>⁠의 표가 왜 저런지 증명하라”는 말은 이상한 말이 된다. 표는 뜻을 정한 것이어서, 왜 그렇게 정했는지 설명할 수 있을 뿐이다([주제 노트 1의 2절](/posts/book-of-proof-topic-2-1-arrow/#s2)).

## 2. 성질은 표로 확인한다 {#s2}

표를 한번 정하고 나면 두 식이 같은지 다른지도 저절로 정해지고, 우리는 확인만 하면 된다. 4.4절의 경우 나누기에 쓰이는 성질을 확인해 보자.

$$
(P\lor Q)\Rightarrow R\;=\;(P\Rightarrow R)\land(Q\Rightarrow R)
$$

<div class="mn-tt" markdown="1">

| $$P$$ | $$Q$$ | $$R$$ | $$P\lor Q$$ | $$P\Rightarrow R$$ | $$Q\Rightarrow R$$ | $$(P\lor Q)\Rightarrow R$$ | $$(P\Rightarrow R)\land(Q\Rightarrow R)$$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$\mathbf{T}$$ | $$\mathbf{T}$$ |
| $$T$$ | $$T$$ | $$F$$ | $$T$$ | $$F$$ | $$F$$ | $$\mathbf{F}$$ | $$\mathbf{F}$$ |
| $$T$$ | $$F$$ | $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$\mathbf{T}$$ | $$\mathbf{T}$$ |
| $$T$$ | $$F$$ | $$F$$ | $$T$$ | $$F$$ | $$T$$ | $$\mathbf{F}$$ | $$\mathbf{F}$$ |
| $$F$$ | $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$T$$ | $$\mathbf{T}$$ | $$\mathbf{T}$$ |
| $$F$$ | $$T$$ | $$F$$ | $$T$$ | $$T$$ | $$F$$ | $$\mathbf{F}$$ | $$\mathbf{F}$$ |
| $$F$$ | $$F$$ | $$T$$ | $$F$$ | $$T$$ | $$T$$ | $$\mathbf{T}$$ | $$\mathbf{T}$$ |
| $$F$$ | $$F$$ | $$F$$ | $$F$$ | $$T$$ | $$T$$ | $$\mathbf{T}$$ | $$\mathbf{T}$$ |

</div>

마지막 두 열이 모든 줄에서 같다. 그래서 “경우마다 $$R$$⁠을 보이면 전체를 보인 것이다”라는 방법을 써도 된다.

## 3. 성질에서 방법으로 {#s3}

성질은 “둘은 같다”는 말이고, 방법은 “그러니 이것 대신 저것을 하라”는 말이다. 책에 나오는 증명 틀과 그 바탕이 되는 성질을 짝지어 보았다.

| 방법 | 바탕이 되는 성질 | 하는 일 |
| --- | --- | --- |
| 직접 증명<br><small>4.3절</small> | $$P\Rightarrow Q$$⁠가 $$F$$⁠인 줄은 $$P$$⁠가 $$T$$⁠, $$Q$$⁠가 $$F$$⁠인 줄뿐이다. | $$P$$⁠를 가정하고 $$Q$$⁠에 이른다. |
| 경우 나누기<br><small>4.4절</small> | $$(P\lor Q)\Rightarrow R$$<br>$$=(P\Rightarrow R)\land(Q\Rightarrow R)$$ | 경우마다 $$R$$⁠에 이른다. |
| 대우 증명<br><small>5.1절</small> | $$P\Rightarrow Q={}\mathord{\sim\mkern3mu} Q\Rightarrow{}\mathord{\sim\mkern3mu} P$$ | $${}\mathord{\sim\mkern3mu} Q$$⁠를 가정하고 $${}\mathord{\sim\mkern3mu} P$$⁠에 이른다. |
| 귀류법<br><small>6.1절</small> | $$P=({}\mathord{\sim\mkern3mu} P)\Rightarrow(C\land{}\mathord{\sim\mkern3mu} C)$$ | $${}\mathord{\sim\mkern3mu} P$$⁠를 가정하고 모순에 이른다. |
| 쌍조건문의 증명<br><small>7.1절</small> | $$P\Leftrightarrow Q$$<br>$$=(P\Rightarrow Q)\land(Q\Rightarrow P)$$ | 두 방향을 따로 보인다. |
| “또는”을 보이기 | $$P\Rightarrow(Q\lor R)$$<br>$$=(P\land{}\mathord{\sim\mkern3mu} Q)\Rightarrow R$$ | $$P$$⁠와 $${}\mathord{\sim\mkern3mu} Q$$⁠를 가정하고 $$R$$⁠에 이른다. |

### 진리표에서 줄 지우기 {#s3-1}

증명이 무슨 일을 하는지는 진리표로 보면 이해하기 쉽다. 아무것도 모를 때는 네 줄이 모두 가능하다.

<div class="mn-fig">
<div class="mn-trio">
<div>
<p class="cap">처음</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th></tr></thead>
<tbody>
<tr><td>\(T\)</td><td>\(T\)</td></tr>
<tr><td>\(T\)</td><td>\(F\)</td></tr>
<tr><td>\(F\)</td><td>\(T\)</td></tr>
<tr><td>\(F\)</td><td>\(F\)</td></tr>
</tbody>
</table>
</div>
<div>
<p class="cap">\(P\Rightarrow Q\)를 증명한 뒤</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th></tr></thead>
<tbody>
<tr><td>\(T\)</td><td>\(T\)</td></tr>
<tr class="gone"><td>×</td><td>×</td></tr>
<tr><td>\(F\)</td><td>\(T\)</td></tr>
<tr><td>\(F\)</td><td>\(F\)</td></tr>
</tbody>
</table>
</div>
<div>
<p class="cap">\(P\)도 안 뒤</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th></tr></thead>
<tbody>
<tr class="keep"><td>\(\mathbf{T}\)</td><td>\(\mathbf{T}\)</td></tr>
<tr class="gone"><td>×</td><td>×</td></tr>
<tr class="gone"><td>×</td><td>×</td></tr>
<tr class="gone"><td>×</td><td>×</td></tr>
</tbody>
</table>
</div>
</div>
</div>

직접 증명은 둘째 줄을 지운다. 거기에 $$P$$⁠라는 사실이 더해지면 아래 두 줄도 지워져 한 줄만 남고, 그 줄에서 $$Q$$⁠는 $$T$$⁠이다. 이것이 긍정 논법이다. 나머지 규칙도 같은 방법으로 읽을 수 있다([주제 노트 4](/posts/book-of-proof-topic-2-4-inference/)).

## 4. 실험: 구조를 바꾸면 방법도 바뀌는가 {#s4}

증명방법이 정말 구조에서 나온다면, 구조를 바꾸었을 때 쓸 수 없게 되는 방법이 있어야 한다. 그래서 $$T$$⁠와 $$F$$ 사이에 “아직 모른다”는 값 $$?$$⁠를 하나 넣어 보았다. 참에 가까운 순서를 $$F<\,?<T$$⁠로 두고, 연산은 이렇게 정한다.

- $$P\land Q$$⁠는 둘 가운데 작은 값, $$P\lor Q$$⁠는 둘 가운데 큰 값이다.
- $$P\Rightarrow Q$$⁠는 $$P\le Q$$⁠이면 $$T$$⁠이고, 그렇지 않으면 $$Q$$⁠의 값이다.
- $${}\mathord{\sim\mkern3mu} P$$⁠는 $$P$$⁠가 $$F$$⁠일 때만 $$T$$⁠이고, 나머지는 $$F$$⁠이다.

$$T$$⁠와 $$F$$⁠만 쓰면 원래의 진리표와 똑같다. 그런데 $$?$$⁠가 들어가면 달라진다.

| 성질 | 새 구조에서 | 결과 |
| --- | --- | --- |
| 긍정 논법 | $$P$$⁠와 $$P\Rightarrow Q$$⁠가 $$T$$⁠이면 $$T\le Q$$⁠이므로 $$Q$$⁠는 $$T$$⁠이다. | 남는다 |
| 부정 논법 | $${}\mathord{\sim\mkern3mu} Q$$⁠가 $$T$$⁠이면 $$Q$$⁠는 $$F$$⁠이다. $$P\le Q$$⁠이므로 $$P$$⁠도 $$F$$⁠이다. | 남는다 |
| <span class="mn-mark">대우의 동치</span> | $$P$$⁠가 $$T$$⁠, $$Q$$⁠가 $$?$$⁠이면 $$P\Rightarrow Q$$⁠는 $$?$$⁠인데 $${}\mathord{\sim\mkern3mu} Q\Rightarrow{}\mathord{\sim\mkern3mu} P$$⁠는 $$F\Rightarrow F$$⁠, 즉 $$T$$⁠이다. | 깨진다 |
| <span class="mn-mark">귀류법의 동치</span> | $$P$$⁠가 $$?$$⁠이면 $${}\mathord{\sim\mkern3mu} P$$⁠는 $$F$$⁠이므로 $$({}\mathord{\sim\mkern3mu} P)\Rightarrow(C\land{}\mathord{\sim\mkern3mu} C)$$⁠는 $$T$$⁠이다. $$P$$⁠는 $$T$$⁠가 아니다. | 깨진다 |

새 구조에서는 모순을 끌어냈다고 해서 $$P$$⁠가 참이라고 할 수 없다. “거짓은 아니다”까지만 알 수 있다. 이런 생각을 따르는 논리를 **직관주의 논리**(intuitionistic logic)라고 한다. 직관주의 논리에서는 보통의 귀류법과 대우 증명을 자유롭게 쓰지 못한다. (위의 세 값 표는 간단한 모형일 뿐이고, 직관주의 논리 전체를 표 하나로 나타낼 수는 없다.)

<div class="mn-box mn-key" markdown="1">

그러니 증명방법이 구조에서 나온다고 본 것은 맞다. 값이 $$T$$⁠와 $$F$$ 둘뿐이라고 정해 두었기 때문에 귀류법을 쓸 수 있는 것이다.

</div>

## 5. 진리표로 정해지는 것은 틀까지 {#s5}

진리표를 보면 증명의 첫 줄과 마지막 줄은 정해지지만, 가운데는 직접 채워야 한다.

<div class="mn-box mn-plain mn-sk" markdown="1">

**증명.** $$n$$⁠이 짝수라고 가정하자. <span class="mn-ref">틀. 진리표에서 온다.</span>

<span class="mn-hole">그러면 어떤 $$a\in\mathbb{Z}$$⁠에 대해 $$n=2a$$⁠이다.</span> <span class="mn-ref">짝수의 정의</span>

<span class="mn-hole">따라서 $$n^2=4a^2=2(2a^2)$$⁠이고 $$2a^2\in\mathbb{Z}$$⁠이다.</span> <span class="mn-ref">정수의 계산</span>

그러므로 $$n^2$$⁠은 짝수이다. <span class="mn-ref">틀. 진리표에서 온다.</span> <span class="mn-qed">■</span>

</div>

진리표에서 $$P$$⁠와 $$Q$$⁠는 $$T$$⁠나 $$F$$⁠가 들어가는 빈칸일 뿐이고, 무슨 뜻인지는 상관이 없다. <span class="mn-nb">“$$n$$</span>⁠이 짝수이면 $$n^2$$⁠은 짝수이다”와 <span class="mn-nb">“$$n$$</span>⁠이 짝수이면 $$n^2$$⁠은 홀수이다”는 진리표에서는 똑같이 $$P\Rightarrow Q$$⁠이다. 하나는 참이고 하나는 거짓인 이유는 짝수의 정의와 정수의 성질에 있다. 여기서는 정수라는 다른 구조를 쓰는 것이다.

## 6. 진리표에서 나오지 않는 방법 {#s6}

원서의 증명방법을 모두 진리표로 설명할 수는 없다. 2.7절에서 보았듯이 $$\forall$$⁠과 $$\exists$$⁠는 $$\land$$⁠와 $$\lor$$⁠를 끝없이 늘어놓은 것이어서, 줄이 유한한 표로는 나타낼 수 없다.

| 방법 | 하는 일 | 어디에서 나오나 |
| --- | --- | --- |
| “모든”을 보이기 | 임의로 하나 잡아 보인다. | $$\forall$$⁠의 뜻 |
| 존재 증명<br><small>7.3절</small> | 하나를 찾아 보인다. | $$\exists$$⁠의 뜻 |
| 반례<br><small>9.1절</small> | 어긋나는 것을 하나 댄다. | $${}\mathord{\sim\mkern3mu}(\forall x,P(x))=\exists x,{}\mathord{\sim\mkern3mu} P(x)$$ |
| $$A\subseteq B$$⁠를 보이기<br><small>8.2절</small> | $$x\in A$$⁠를 가정하고 $$x\in B$$⁠에 이른다. | 부분집합의 정의 |
| 귀납법<br><small>10.1절</small> | 첫째를 보이고, $$k$$⁠에서 $$k+1$$⁠로 넘어간다. | **자연수**의 성질. 실수 전체에는 쓸 수 없다. |

예를 들어 귀납법은 명제의 구조와는 상관이 없고, 자연수의 구조 때문에 쓸 수 있는 방법이다. 그러니 질문을 조금 넓혀서 “증명방법은 구조의 성질에서 나온다”고 하면 이런 방법까지 설명이 된다. 바탕이 되는 구조가 진리표 하나만은 아닌 것이다.

## 7. 질문에 다시 답하면 {#s7}

<div class="mn-box mn-key" markdown="1">

진리표는 $$\{T,F\}$$⁠에 얹은 구조이고, 동치와 추론 규칙은 그 구조의 성질이며, 증명방법은 그 성질을 할 일로 바꾼 것이다. 증명 한 편을 쓰려면 여기에 $$\forall$$⁠과 $$\exists$$⁠의 뜻, 그리고 다루는 대상(정수, 집합, 자연수)의 구조까지 필요하다.

</div>

### 확인해 보기 {#s7-1}

다음은 구조, 성질, 방법 중 어디에 들어갈까?

1. $$P\land Q$$⁠는 둘 다 참일 때만 참이다.
1. $${}\mathord{\sim\mkern3mu}(P\lor Q)=({}\mathord{\sim\mkern3mu} P)\land({}\mathord{\sim\mkern3mu} Q)$$⁠이다.
1. $$x$$⁠가 짝수인 경우와 홀수인 경우로 나누자.
1. $$P\lor{}\mathord{\sim\mkern3mu} P$$⁠는 언제나 참이다.
1. 귀류법을 위해 $$\sqrt2$$⁠가 유리수라고 가정하자.
{: .mn-alpha }

<div class="mn-ans" markdown="1">

**답.** (a)는 구조다. $$\land$$⁠의 뜻을 정한 말이다. (b)와 (d)는 성질이다. 표로 확인한다. (d)는 [4절](#s4)의 새 구조에서 깨진다<span class="mn-nb">($$P$$</span>⁠가 $$?$$⁠이면 $$?\lor F$$⁠, 즉 $$?$$⁠이다). (c)와 (e)는 방법이다. (c)는 (d)와 [2절](#s2)의 동치에서, (e)는 $$P=({}\mathord{\sim\mkern3mu} P)\Rightarrow(C\land{}\mathord{\sim\mkern3mu} C)$$⁠에서 나온다.

</div>

**2장 주제 노트 다섯 편**

1. [화살표 ⇒에 대한 고찰](/posts/book-of-proof-topic-2-1-arrow/)
1. **진리표와 증명방법 (이 글)**
1. [유계와 연속, 옮기고 부정하기](/posts/book-of-proof-topic-2-3-continuity-bounded/)
1. [긍정, 부정, 소거로 증명하기](/posts/book-of-proof-topic-2-4-inference/)
1. [결국 “문해력” 문제](/posts/book-of-proof-topic-2-5-literacy/)

Richard Hammack, [Book of Proof](https://richardhammack.github.io/BookOfProof/) 3판(2018)의 2.5, 2.6, 2.11절과 4~10장의 증명 틀을 읽고 정리했다. 원서는 CC BY-NC-ND 4.0으로 공개되어 있다.
{: .mn-source }
