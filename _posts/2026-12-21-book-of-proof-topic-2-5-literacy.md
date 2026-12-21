---
title: 결국 “문해력” 문제 (Book of Proof 2장 주제 노트 5)
description: 논리와 증명은 결국 문해력 문제일까? 증명에서 읽으면 나오는 부분과 생각해 내야 하는 부분을 나누어 보고, 한국어로 수학 문장을 읽을 때 헷갈리는 곳을 정리했다.
date: 2026-12-21 13:45:00 +0900
categories: [수학 공부, Book of Proof]
tags: [Book of Proof, 논리, 증명, 수학의 언어]
math_note: true
---

Richard Hammack의 [Book of Proof](https://richardhammack.github.io/BookOfProof/) 2장(논리)을 읽다가 궁금했던 것을 정리한 노트다. 2.9절처럼 점이 있는 번호는 원서의 절, 3절처럼 점이 없는 번호는 이 글의 절을 가리킨다.
{: .mn-lead }

<div class="mn-box mn-prop" markdown="1">

궁금한 점
{: .mn-cap }

논리를 배우고 증명을 하는 일은 결국 문해력 문제일까?

</div>

많은 부분은 그렇다. 증명의 첫 줄과 마지막 줄, 그리고 무엇을 찾아야 하는지는 문장을 제대로 읽으면 정해진다. 그래도 남는 빈칸이 있고, 그것은 생각해 내야 한다. [주제 노트 1](/posts/book-of-proof-topic-2-1-arrow/)에 나온 말로 하면 문해력은 필요조건이지만 충분조건은 아니다. 다만 읽지 못하면 빈칸이 어디에 있는지도 알 수 없으니, 먼저 읽는 연습부터 해야 한다.

2장의 마지막인 2.12절에도 비슷한 말이 나온다. 앞으로 논리 기호는 거의 쓰지 않지만, 문장을 읽고 쓸 때마다 머릿속에서 그 기호로 문장을 분석한다는 것이다.

## 1. 증명에서 읽기는 얼마나 될까 {#s1}

쉬운 명제를 하나 증명하면서 줄마다 표시해 보았다. 문장을 읽기만 하면 쓸 수 있는 줄은 <span class="mn-hyp">읽기</span>, 생각해 내야 하는 줄은 <span class="mn-goal">**발상**</span>이다.

<span class="mn-st">명제</span> 함수 $$f,g:A\to\mathbb{R}$$⁠이 유계이면 $$f+g$$⁠도 유계이다.

<div class="mn-box mn-plain mn-sk" markdown="1">

**증명.** $$f$$⁠와 $$g$$⁠가 유계라고 가정하자. <span class="mn-ref mn-read">읽기</span>

그러면 실수 $$M_1$$⁠이 있어서 모든 $$x\in A$$⁠에 대해 $$\lvert f(x)\rvert \le M_1$$⁠이다. <span class="mn-ref mn-read">읽기</span>

또 실수 $$M_2$$⁠가 있어서 모든 $$x\in A$$⁠에 대해 $$\lvert g(x)\rvert \le M_2$$⁠이다. <span class="mn-ref mn-read">읽기</span>

$$M=M_1+M_2$$⁠라 하자. <span class="mn-ref mn-red">**발상**</span>

$$x\in A$$⁠를 임의로 잡자. <span class="mn-ref mn-read">읽기</span>

$$\lvert f(x)+g(x)\rvert \le\lvert f(x)\rvert +\lvert g(x)\rvert \le M_1+M_2=M$$⁠이다. <span class="mn-ref mn-red">**발상**</span>

$$x$$⁠는 임의로 잡은 것이므로 $$f+g$$⁠는 유계이다. <span class="mn-ref mn-read">읽기</span> <span class="mn-qed">■</span>

</div>

일곱 줄 가운데 다섯 줄이 읽기에서 나왔다. 하나씩 보면 이렇다.

- “~이면”을 읽으면 첫 줄이 나온다.
- 유계의 정의가 $$\exists M\,\forall x$$⁠임을 읽으면 둘째, 셋째 줄이 나온다. 가정에 있는 $$\exists$$⁠는 이미 있는 것이니 받아서 쓰면 된다. 두 함수의 한계가 같다는 말은 없으므로 이름을 $$M_1$$⁠, $$M_2$$⁠로 다르게 붙이는 것도 읽기이다.
- 결론에 있는 $$\exists$$⁠는 직접 내놓아야 한다. 그래서 <span class="mn-nb">“$$M$$</span>⁠을 하나 찾아야 한다”는 빈칸이 생긴다. 빈칸이 있다는 것까지는 읽으면 알 수 있지만, $$M_1+M_2$$⁠를 넣는 것은 생각해 내야 한다.

## 2. 일상의 문해력과 무엇이 다른가 {#s2}

글을 잘 읽는 사람도 수학 문장은 어려워한다. 평소에는 상황과 눈치로 빈 곳을 채우며 듣는데, 수학에서는 적힌 것만 읽어야 하기 때문이다.

| 말 | 일상에서 | 수학에서 |
| --- | --- | --- |
| ~이면 | “숙제를 다 하면 게임해도 돼”에는 안 하면 안 된다는 뜻이 들어 있다. | 조건이 거짓일 때에 대해서는 아무 말도 하지 않는다. |
| 또는 | “커피 또는 차”는 하나만 고르라는 말이다. | 둘 다여도 된다. |
| 어떤 ~가 있다 | “몇 명은 왔어”라고 하면 다 오지는 않았다고 듣는다. | 하나 이상이다. 전부여도 된다. |
| 예를 들면 | 예 두어 개면 납득한다. | “모든”은 예로 보일 수 없다. 깨는 데는 예 하나로 충분하다. |
| 가깝다, 크다 | 듣는 사람이 알아서 짐작한다. | 얼마나인지 $$\varepsilon$$⁠, $$\delta$$⁠, $$M$$⁠으로 적는다. |

## 3. 한국어로 읽을 때 헷갈리는 곳 {#s3}

### 한국어 어순과 논리의 순서 {#s3-1}

기호 논리는 정해지는 순서대로 적고, 영어 문장도 대체로 그 순서를 따른다. 그런데 한국어는 “있다”가 맨 끝에 오기 때문에 $$\delta$$⁠가 소개되기도 전에 쓰인다. 연속의 정의(2.9절 연습문제 5번)를 예로 들면 이렇다.

<div class="mn-fig">
<svg viewBox="0 0 690 214" role="img" aria-label="한국어 문장은 모든 양수 엡실론에 대해, 델타 조건, 양수 델타가 있다의 차례이고 기호는 엡실론, 델타, 델타 조건의 차례여서 둘째와 셋째를 잇는 선이 엇갈린다.">
<text class="mut lft" x="8" y="20">한국어 문장</text>
<path class="arr" d="M88,70V146"/>
<path class="line" d="M345,70L510,146"/>
<path class="hot thin" d="M617,70L240,146"/>
<rect class="band" x="12" y="34" width="152" height="36" rx="9"/><text x="88" y="57">모든 양수 <tspan class="it">ε</tspan>에 대해</text>
<rect class="butter" x="187" y="34" width="316" height="36" rx="9"/><text x="345" y="57">|<tspan class="it">x</tspan> − <tspan class="it">a</tspan>| &lt; <tspan class="it">δ</tspan>이면 |<tspan class="it">f</tspan>(<tspan class="it">x</tspan>) − <tspan class="it">f</tspan>(<tspan class="it">a</tspan>)| &lt; <tspan class="it">ε</tspan>이 되는</text>
<rect class="peach" x="552" y="34" width="130" height="36" rx="9"/><text x="617" y="57">양수 <tspan class="it">δ</tspan>가 있다</text>
<rect class="band" x="46" y="146" width="84" height="36" rx="9"/><text x="88" y="169">∀<tspan class="it">ε</tspan> &gt; 0</text>
<rect class="peach" x="198" y="146" width="84" height="36" rx="9"/><text x="240" y="169">∃<tspan class="it">δ</tspan> &gt; 0</text>
<rect class="butter" x="360" y="146" width="300" height="36" rx="9"/><text x="510" y="169">∀<tspan class="it">x</tspan>, |<tspan class="it">x</tspan> − <tspan class="it">a</tspan>| &lt; <tspan class="it">δ</tspan> ⇒ |<tspan class="it">f</tspan>(<tspan class="it">x</tspan>) − <tspan class="it">f</tspan>(<tspan class="it">a</tspan>)| &lt; <tspan class="it">ε</tspan></text>
<text class="mut lft" x="8" y="206">기호의 순서</text>
</svg>
</div>

영어 원문은 For every positive number $$\varepsilon$$⁠, there is a positive number $$\delta$$ for which …로 이어져서 선이 엇갈리지 않는다. 한국어 정의가 유난히 어렵게 느껴지는 데는 어순 탓도 있는 셈이다. 한국어 문장은 끝까지 읽은 다음 순서를 다시 맞추어 보아야 한다.

### 모양은 같은데 순서가 다른 문장 {#s3-2}

더 헷갈리는 것도 있다. 원서의 다음 두 문장은 한국어로 옮기면 모양이 똑같아진다.

| 문장 | 뜻 |
| --- | --- |
| 모든 실수 $$x$$⁠에 대해 $$y^3=x$$⁠인 실수 $$y$$⁠가 있다.<br><small>2.10절의 예</small> | $$\forall x\in\mathbb{R},\ \exists y\in\mathbb{R},\ y^3=x$$<br> $$x$$⁠마다 $$y$$⁠가 다르다. |
| 모든 실수 $$x$$⁠에 대해 $$a+x=x$$⁠인 실수 $$a$$⁠가 존재한다.<br><small>2.9절 연습문제 7번</small> | $$\exists a\in\mathbb{R},\ \forall x\in\mathbb{R},\ a+x=x$$<br> 하나의 $$a$$(즉 $$0$$⁠)가 모든 $$x$$⁠에 통한다. |

한국어만 보면 어느 순서인지 정해지지 않는다. 영어 원문은 둘째 문장에서 There exists a real number $$a$$⁠를 앞에 두어 순서를 드러낸다. 그러니 읽을 때는 이것이 $$x$$⁠마다 달라져도 되는지 확인하고, 쓸 때는 순서가 보이게 써야 한다.

실수 $$a$$⁠가 있어서, 모든 실수 $$x$$⁠에 대해 $$a+x=x$$⁠이다.
{: .mn-say }

### 부정과 “모든”이 만날 때 {#s3-3}

“모든 학생이 오지 않았다”는 두 가지로 읽힌다.

$$\forall x,\ {}\mathord{\sim\mkern3mu} P(x)$$ &emsp; 한 명도 오지 않았다.
{: .mn-say }

$${}\mathord{\sim\mkern3mu}(\forall x,\ P(x))$$ &emsp; 모두 온 것은 아니다. 몇 명은 왔을 수 있다.
{: .mn-say }

수학에서는 “어느 것도 ~가 아니다”와 “모두 ~인 것은 아니다”로 구별해서 쓴다. 2.7절 끝에서 말한 All integers are not even의 문제가 한국어에도 있는 셈이다.

### “어떤”의 두 가지 뜻 {#s3-4}

“어떤 $$x$$⁠에 대해 $$P(x)$$⁠이다”는 $$\exists$$⁠이고, “어떤 $$x$$⁠에 대해서도 $$P(x)$$⁠이다”는 $$\forall$$⁠이다. 조사 하나로 양화사가 바뀌는 것이다. 영어의 any도 비슷하다. 헷갈리면 “적어도 하나”나 “모든”으로 바꾸어 읽으면 된다.

## 4. 수학 문장을 읽을 때 확인할 것 {#s4}

| | 질문 | 알게 되는 것 |
| --- | --- | --- |
| 1 | 글자마다 어느 집합의 원소인가? | 할 수 있는 계산 |
| 2 | 양화사는 무엇이고 어떤 차례인가? 숨은 $$\forall$$⁠은 없는가? | 누가 먼저 정해지는가<br><small>[주제 노트 3](/posts/book-of-proof-topic-2-3-continuity-bounded/)</small> |
| 3 | 화살표가 있는가? 앞은 무엇이고 뒤는 무엇인가? | 첫 줄과 마지막 줄<br><small>[주제 노트 1](/posts/book-of-proof-topic-2-1-arrow/), [2](/posts/book-of-proof-topic-2-2-table-and-proof/)</small> |
| 4 | 단어를 정의로 풀면 무엇이 되는가? | 가운데에 쓸 재료<br><small>[주제 노트 4](/posts/book-of-proof-topic-2-4-inference/)</small> |
| 5 | 부정하면 무엇이 되는가? | 반례의 꼴, 대우와 귀류법의 가정<br><small>[주제 노트 3](/posts/book-of-proof-topic-2-3-continuity-bounded/)</small> |

다섯째는 내가 문장을 이해했는지 확인하는 데도 쓸 수 있다. 부정문을 쓰지 못하면 아직 제대로 읽지 못한 것이다.

## 5. 문해력만으로는 안 되는 것 {#s5}

골드바흐 추측을 보자(2.9절).

2보다 큰 모든 짝수는 두 소수의 합이다.
{: .mn-say }

읽는 데는 아무 문제가 없는 문장이다. $$\forall n\in X,\ \exists p,q\in P,\ n=p+q$$⁠이다. 첫 줄은 <span class="mn-nb">“$$n$$</span>⁠을 2보다 큰 짝수라 하자”이고, 할 일은 $$p$$⁠와 $$q$$⁠를 찾는 것이다. 부정문도 쓸 수 있다. 그런데 $$p$$⁠와 $$q$$⁠를 어떻게 찾을지는 아직 아무도 모른다. 문장을 읽는 것만으로는 여기까지다.

| 읽기가 해 주는 일 | 읽기가 해 주지 않는 일 |
| --- | --- |
| 무엇을 가정하고 무엇을 보일지 정한다. | 참인지 거짓인지 짐작한다. |
| 무엇을 내놓아야 하는지 알려 준다. | 내놓을 $$M$$⁠, $$\delta$$⁠, 반례를 찾는다. |
| 쓸 수 있는 정의를 알려 준다. | 어느 정리가 통할지 고른다. |
| 틀린 줄을 찾아낸다. | 막혔을 때 다른 길을 떠올린다. |

오른쪽 칸은 예를 많이 다루어 보고 증명을 많이 따라 써 보아야 는다. 그래도 2장에서 논리를 먼저 배우는 데는 이유가 있다. 왼쪽 칸은 연습하면 거의 기계적으로 할 수 있고, 그만큼 오른쪽 칸에 신경을 더 쓸 수 있다.

<div class="mn-box mn-key" markdown="1">

다섯 노트를 이어 보면 이렇다. 화살표의 뜻을 알아보고(1), 그것이 왜 증명방법이 되는지 보고(2), 문장을 기호로 옮겨 부정해 보고(3), 규칙을 써서 한 줄씩 증명했다(4). 모두 적힌 것을 적힌 대로 읽는 연습이었다(5).

</div>

## 6. 스스로 해 보기 {#s6}

다음을 기호로 옮기고, 참인지 거짓인지 말해 보자.

1. 모든 실수에 대해 그보다 큰 자연수가 있다.
1. 가장 큰 정수는 없다.
1. 제곱이 음수인 실수는 없다.
1. 실수 $$m$$⁠이 있어서, 모든 실수 $$x$$⁠에 대해 $$x^2\ge m$$⁠이다.
1. (d)를 부정해 보자.
{: .mn-alpha }

<div class="mn-ans" markdown="1">

**답.**

1. $$\forall x\in\mathbb{R},\ \exists n\in\mathbb{N},\ n>x$$⁠. 참. $$n$$⁠은 $$x$$⁠에 따라 달라진다.
1. $${}\mathord{\sim\mkern3mu}(\exists m\in\mathbb{Z},\ \forall n\in\mathbb{Z},\ n\le m)$$⁠, 즉 $$\forall m\in\mathbb{Z},\ \exists n\in\mathbb{Z},\ n>m$$⁠. 참. $$n=m+1$$⁠을 내놓는다.
1. $${}\mathord{\sim\mkern3mu}(\exists x\in\mathbb{R},\ x^2<0)$$⁠, 즉 $$\forall x\in\mathbb{R},\ x^2\ge0$$⁠. 참.
1. $$\exists m\in\mathbb{R},\ \forall x\in\mathbb{R},\ x^2\ge m$$⁠. 참. $$m=0$$⁠을 내놓는다.
1. $$\forall m\in\mathbb{R},\ \exists x\in\mathbb{R},\ x^2<m$$⁠. 거짓. $$m=0$$⁠이면 그런 $$x$$⁠가 없다.
{: .mn-alpha }

</div>

**2장 주제 노트 다섯 편**

1. [화살표 ⇒에 대한 고찰](/posts/book-of-proof-topic-2-1-arrow/)
1. [진리표와 증명방법](/posts/book-of-proof-topic-2-2-table-and-proof/)
1. [유계와 연속, 옮기고 부정하기](/posts/book-of-proof-topic-2-3-continuity-bounded/)
1. [긍정, 부정, 소거로 증명하기](/posts/book-of-proof-topic-2-4-inference/)
1. **결국 “문해력” 문제 (이 글)**

인용한 문장은 Richard Hammack, [Book of Proof](https://richardhammack.github.io/BookOfProof/) 3판(2018)의 2.7절, 2.9절 연습문제 5번과 7번(59쪽), 2.10절에서 왔다. 2장의 마지막 말은 2.12절(64쪽)에 있다. 원서는 CC BY-NC-ND 4.0으로 공개되어 있다.
{: .mn-source }
