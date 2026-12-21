---
title: 긍정, 부정, 소거로 증명하기 — Book of Proof 2장 주제 노트 4
description: 긍정 논법, 부정 논법, 소거법이 실제 증명에서 어떻게 쓰이는지 쉬운 명제 네 개로 한 줄씩 확인한다.
date: 2026-12-21 13:44:00 +0900
categories: [수학 공부, Book of Proof]
tags: [Book of Proof, 논리, 증명]
math_note: true
---

Richard Hammack의 [Book of Proof](https://richardhammack.github.io/BookOfProof/) 2장(논리)을 읽다가 생긴 물음을 정리한 노트이다. 2.11절처럼 점이 있는 번호는 원서의 절이고, 3절처럼 점이 없는 번호는 이 글의 절이다.
{: .mn-lead }

<div class="mn-box mn-prop" markdown="1">

물음
{: .mn-cap }

진리표에서 긍정 논법, 부정 논법, 소거법이 나온다. 이것으로 실제 증명을 어떻게 하는가?

</div>

**답부터.** 증명의 한 줄 한 줄이 이 규칙들을 쓰는 일이다. **이미 가진 화살표나 “또는”**(정의, 알려진 사실, 앞에서 증명한 명제)에 **지금 아는 사실**을 끼워 새 사실을 얻는다. 쉬운 명제 네 개로 줄마다 어떤 규칙이 쓰이는지 적어 본다.

## 1. 규칙은 살아남은 줄에서 나온다 {#s1}

전제가 모두 $$T$$⁠인 줄만 남기고 나머지를 지운다. 세 규칙 모두 **한 줄만** 남는다. 그 줄에서 결론을 읽는다.

<div class="mn-fig">
<div class="mn-trio">
<div>
<p class="cap">긍정 논법</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th><th>\(P\Rightarrow Q\)</th></tr></thead>
<tbody>
<tr class="keep"><td>\(\mathbf{T}\)</td><td>\(\mathbf{T}\)</td><td>\(T\)</td></tr>
<tr class="gone"><td>\(T\)</td><td>\(F\)</td><td>\(F\)</td></tr>
<tr class="gone"><td>\(F\)</td><td>\(T\)</td><td>\(T\)</td></tr>
<tr class="gone"><td>\(F\)</td><td>\(F\)</td><td>\(T\)</td></tr>
</tbody>
</table>
<div class="mn-infer"><p>\(P\Rightarrow Q\)</p><p>\(P\)</p><p class="con">\(Q\)</p></div>
</div>
<div>
<p class="cap">부정 논법</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th><th>\(P\Rightarrow Q\)</th><th>\({}\mathord{\sim\mkern3mu}Q\)</th></tr></thead>
<tbody>
<tr class="gone"><td>\(T\)</td><td>\(T\)</td><td>\(T\)</td><td>\(F\)</td></tr>
<tr class="gone"><td>\(T\)</td><td>\(F\)</td><td>\(F\)</td><td>\(T\)</td></tr>
<tr class="gone"><td>\(F\)</td><td>\(T\)</td><td>\(T\)</td><td>\(F\)</td></tr>
<tr class="keep"><td>\(\mathbf{F}\)</td><td>\(F\)</td><td>\(T\)</td><td>\(T\)</td></tr>
</tbody>
</table>
<div class="mn-infer"><p>\(P\Rightarrow Q\)</p><p>\({}\mathord{\sim\mkern3mu}Q\)</p><p class="con">\({}\mathord{\sim\mkern3mu}P\)</p></div>
</div>
<div>
<p class="cap">소거법</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th><th>\(P\lor Q\)</th><th>\({}\mathord{\sim\mkern3mu}P\)</th></tr></thead>
<tbody>
<tr class="gone"><td>\(T\)</td><td>\(T\)</td><td>\(T\)</td><td>\(F\)</td></tr>
<tr class="gone"><td>\(T\)</td><td>\(F\)</td><td>\(T\)</td><td>\(F\)</td></tr>
<tr class="keep"><td>\(F\)</td><td>\(\mathbf{T}\)</td><td>\(T\)</td><td>\(T\)</td></tr>
<tr class="gone"><td>\(F\)</td><td>\(F\)</td><td>\(F\)</td><td>\(T\)</td></tr>
</tbody>
</table>
<div class="mn-infer"><p>\(P\lor Q\)</p><p>\({}\mathord{\sim\mkern3mu}P\)</p><p class="con">\(Q\)</p></div>
</div>
</div>
</div>

### 흉내만 낸 규칙 {#s1-1}

비슷해 보이지만 **두 줄이 남는** 것이 있다. 남은 줄끼리 답이 갈리므로 결론을 낼 수 없다. 4는 짝수이지만 6의 배수가 아니라는 것을 떠올리면 된다.

| 틀린 추론 | 남는 줄 | 이렇게 틀린다 |
| --- | --- | --- |
| $$P\Rightarrow Q$$⁠와 $$Q$$⁠에서 $$P$$ | $$P$$⁠는 $$T$$⁠일 수도 $$F$$⁠일 수도 있다. | 6의 배수이면 짝수이다. 4는 짝수이다. 그러므로 4는 6의 배수이다? |
| $$P\Rightarrow Q$$⁠와 $${}\mathord{\sim\mkern3mu} P$$⁠에서 $${}\mathord{\sim\mkern3mu} Q$$ | $$Q$$⁠는 $$T$$⁠일 수도 $$F$$⁠일 수도 있다. | 4는 6의 배수가 아니다. 그러므로 4는 짝수가 아니다? |
| $$P\lor Q$$⁠와 $$P$$⁠에서 $${}\mathord{\sim\mkern3mu} Q$$ | $$Q$$⁠는 $$T$$⁠일 수도 $$F$$⁠일 수도 있다. | $$xy=0$$⁠이면 $$x=0$$ 또는 $$y=0$$⁠이다. $$x=0$$⁠이다. 그러므로 $$y\neq0$$⁠이다? |

## 2. 긍정 논법으로 {#s2}

<span class="mn-st">명제 1</span> $$n\in\mathbb{Z}$$⁠라 하자. $$n$$⁠이 홀수이면 $$n^2$$⁠은 홀수이다.

**증명.**

<div class="mn-steps" markdown="1">

<span class="mn-sn">(1)</span> $$n$$⁠이 홀수라고 가정하자. <span class="mn-ref">직접 증명의 첫 줄</span>

<span class="mn-sn">(2)</span> 그러면 어떤 $$a\in\mathbb{Z}$$⁠에 대해 $$n=2a+1$$⁠이다. <span class="mn-ref mn-rule">&#91;긍정 논법&#93;</span>

<span class="mn-sn">(3)</span> 따라서 $$n^2=4a^2+4a+1=2(2a^2+2a)+1$$⁠이다. <span class="mn-ref">계산</span>

<span class="mn-sn">(4)</span> $$2a^2+2a\in\mathbb{Z}$$⁠이므로 $$n^2$$⁠은 홀수이다. <span class="mn-ref mn-rule">&#91;긍정 논법&#93;</span> <span class="mn-qed">■</span>

</div>

(2)와 (4)에서 쓴 화살표는 홀수의 정의(4.2절)이다. 정의는 양쪽 화살표여서 두 방향으로 쓸 수 있다.

<div class="mn-fig">
<div class="mn-trio">
<div>
<p class="cap">(2)</p>
<div class="mn-infer"><p>\(n\)이 홀수이다 \(\Rightarrow\) \(n=2a+1\)인 \(a\in\mathbb{Z}\)가 있다</p><p>\(n\)이 홀수이다</p><p class="con">\(n=2a+1\)인 \(a\in\mathbb{Z}\)가 있다</p></div>
</div>
<div>
<p class="cap">(4)</p>
<div class="mn-infer"><p>\(2b+1\) 꼴이다 \(\Rightarrow\) 홀수이다</p><p>\(n^2\)은 \(2b+1\) 꼴이다</p><p class="con">\(n^2\)은 홀수이다</p></div>
</div>
</div>
</div>

“정의에 의해”, “정리에 의해”라는 말은 거의 언제나 긍정 논법을 쓴다는 표시이다.

## 3. 부정 논법으로 {#s3}

<span class="mn-st">명제 2</span> $$n\in\mathbb{Z}$$⁠라 하자. $$n^2$$⁠이 짝수이면 $$n$$⁠은 짝수이다.

$$n^2=2a$$⁠에서 곧장 $$n$$⁠으로 가려면 제곱근이 나와 막힌다. 그런데 명제 1이라는 화살표가 이미 있다. 그것을 거꾸로 타면 된다.

**증명.**

<div class="mn-steps" markdown="1">

<span class="mn-sn">(1)</span> $$n^2$$⁠이 짝수라고 가정하자. <span class="mn-ref">첫 줄</span>

<span class="mn-sn">(2)</span> 정수는 짝수이면서 홀수일 수 없으므로 $$n^2$$⁠은 홀수가 아니다. <span class="mn-ref mn-rule">&#91;긍정 논법&#93;</span>

<span class="mn-sn">(3)</span> 명제 1에 의해, $$n$$⁠이 홀수이면 $$n^2$$⁠은 홀수이다. <span class="mn-ref">가진 화살표</span>

<span class="mn-sn">(4)</span> (2)와 (3)에서 $$n$$⁠은 홀수가 아니다. <span class="mn-ref mn-rule">&#91;부정 논법&#93;</span>

<span class="mn-sn">(5)</span> 정수는 짝수이거나 홀수이므로 $$n$$⁠은 짝수이다. <span class="mn-ref mn-rule">&#91;소거법&#93;</span> <span class="mn-qed">■</span>

</div>

5장의 대우 증명은 이 과정을 틀로 만든 것이다. 명제 1을 보이는 일이 곧 명제 2의 대우를 보이는 일이었다.

## 4. 소거법으로 {#s4}

<span class="mn-st">명제 3</span> $$x\in\mathbb{R}$$⁠이라 하자. $$x^2=x$$⁠이고 $$x\neq0$$⁠이면 $$x=1$$⁠이다.

**증명.**

<div class="mn-steps" markdown="1">

<span class="mn-sn">(1)</span> $$x^2=x$$⁠이고 $$x\neq0$$⁠이라고 가정하자. <span class="mn-ref">첫 줄</span>

<span class="mn-sn">(2)</span> $$x^2-x=0$$⁠이므로 $$x(x-1)=0$$⁠이다. <span class="mn-ref">계산</span>

<span class="mn-sn">(3)</span> 두 실수의 곱이 $$0$$⁠이면 적어도 하나는 $$0$$⁠이다. 그러므로 $$x=0$$ 또는 $$x-1=0$$⁠이다. <span class="mn-ref mn-rule">&#91;긍정 논법&#93;</span>

<span class="mn-sn">(4)</span> $$x\neq0$$⁠이므로 $$x-1=0$$⁠이다. <span class="mn-ref mn-rule">&#91;소거법&#93;</span>

<span class="mn-sn">(5)</span> 그러므로 $$x=1$$⁠이다. <span class="mn-ref">계산</span> <span class="mn-qed">■</span>

</div>

소거법을 쓰려면 먼저 “또는”이 있어야 한다. (3)이 그 “또는”을 만들고, (4)가 한쪽을 지운다. 방정식을 인수분해해서 푸는 일이 모두 이 꼴이다.

## 5. 셋을 함께 {#s5}

<span class="mn-st">명제 4</span> $$p\in\mathbb{N}$$⁠이라 하자. $$p$$⁠가 소수이고 $$p>2$$⁠이면 $$p$$⁠는 홀수이다.

**증명.**

<div class="mn-steps" markdown="1">

<span class="mn-sn">(1)</span> $$p$$⁠가 소수이고 $$p>2$$⁠라고 가정하자. <span class="mn-ref">첫 줄</span>

<span class="mn-sn">(2)</span> $$p$$⁠가 짝수라면 $$2$$⁠는 $$p$$⁠의 약수이다. <span class="mn-ref mn-rule">&#91;긍정 논법&#93;</span>

<span class="mn-sn">(3)</span> 그러면 $$1<2<p$$⁠이므로 $$p$$⁠의 양의 약수는 $$1$$⁠, $$2$$⁠, $$p$$⁠로 적어도 셋이다. 소수는 양의 약수가 정확히 둘이므로 $$p$$⁠는 소수가 아니다. <span class="mn-ref mn-rule">&#91;부정 논법&#93;</span>

<span class="mn-sn">(4)</span> 그러므로 $$p$$⁠가 짝수이면 $$p$$⁠는 소수가 아니다. <span class="mn-ref">새로 만든 화살표</span>

<span class="mn-sn">(5)</span> 그런데 $$p$$⁠는 소수이다. 그러므로 $$p$$⁠는 짝수가 아니다. <span class="mn-ref mn-rule">&#91;부정 논법&#93;</span>

<span class="mn-sn">(6)</span> $$p$$⁠는 짝수이거나 홀수이므로 $$p$$⁠는 홀수이다. <span class="mn-ref mn-rule">&#91;소거법&#93;</span> <span class="mn-qed">■</span>

</div>

(2)와 (3)은 <span class="mn-nb">“$$p$$</span>⁠가 짝수라면”이라는 *임시 가정* 아래에서 한 말이다. (4)에서 화살표로 묶는 순간 그 가정은 끝난다. (5)부터는 다시 $$p$$⁠에 대해 정말로 아는 것만 쓴다.

## 6. 셋은 사실 하나이다 {#s6}

부정 논법과 소거법은 동치인 식으로 바꾸면 긍정 논법이 된다.

| 규칙 | 바꾸어 쓰면 | 긍정 논법으로 |
| --- | --- | --- |
| 부정 논법 | $$P\Rightarrow Q={}\mathord{\sim\mkern3mu} Q\Rightarrow{}\mathord{\sim\mkern3mu} P$$ | $${}\mathord{\sim\mkern3mu} Q$$⁠를 넣으면 $${}\mathord{\sim\mkern3mu} P$$ |
| 소거법 | $$P\lor Q={}\mathord{\sim\mkern3mu} P\Rightarrow Q$$ | $${}\mathord{\sim\mkern3mu} P$$⁠를 넣으면 $$Q$$ |

<div class="mn-box mn-key" markdown="1">

**증명이 막히면 두 가지를 묻는다.** 내가 가진 화살표와 “또는”은 무엇인가? 거기에 끼울 사실은 무엇인가?

</div>

## 7. 스스로 해 보기 {#s7}

### 누가 왔을까 {#s7-1}

민수가 왔으면 지연도 왔다. 지연과 하준 가운데 적어도 한 사람은 왔다. 지연은 오지 않았다. 민수와 하준은 왔는가? 어떤 규칙을 썼는가?

### 빈칸 채우기 {#s7-2}

$$x,y\in\mathbb{Z}$$⁠라 하자. $$xy$$⁠가 홀수이면 $$x$$⁠는 홀수이다.

<div class="mn-box mn-plain mn-sk" markdown="1">

**증명.** $$xy$$⁠가 홀수라고 가정하자.

$$x$$⁠가 짝수라면 어떤 $$a\in\mathbb{Z}$$⁠에 대해 $$x=$$ <span class="mn-hole">&#91;&nbsp;(가)&nbsp;&#93;</span>이고, $$xy=2(ay)$$⁠이므로 $$xy$$⁠는 <span class="mn-hole">&#91;&nbsp;(나)&nbsp;&#93;</span>이다.

그런데 $$xy$$⁠는 홀수이므로 짝수가 아니다. 그러므로 <span class="mn-hole">&#91;&nbsp;(다)&nbsp;&#93;</span>에 의해 $$x$$⁠는 짝수가 아니다.

$$x$$⁠는 짝수이거나 홀수이므로 <span class="mn-hole">&#91;&nbsp;(라)&nbsp;&#93;</span>에 의해 $$x$$⁠는 홀수이다. <span class="mn-qed">■</span>

</div>

### 맞는 추론인가 {#s7-3}

1. $$n$$⁠이 4의 배수이면 $$n$$⁠은 짝수이다. $$n$$⁠은 짝수가 아니다. 그러므로 $$n$$⁠은 4의 배수가 아니다.
1. $$f$$⁠가 $$c$$⁠에서 미분가능하면 $$f$$⁠는 $$c$$⁠에서 연속이다. $$f$$⁠는 $$c$$⁠에서 연속이다. 그러므로 $$f$$⁠는 $$c$$⁠에서 미분가능하다.
{: .mn-alpha }

<div class="mn-ans" markdown="1">

**답.** **누가 왔을까**: 부정 논법으로 민수는 오지 않았고, 소거법으로 하준은 왔다. **빈칸**: (가) $$2a$$ (나) 짝수 (다) 부정 논법 (라) 소거법. **(a)** 맞다. 부정 논법이다. **(b)** 틀리다. $$Q$$⁠에서 $$P$$⁠를 끌어냈다. $$f(x)=\lvert x\rvert$$⁠는 $$0$$⁠에서 연속이지만 미분가능하지 않다.

</div>

**2장 주제 노트 다섯 편**

1. [화살표 ⇒에 대한 고찰](/posts/book-of-proof-topic-2-1-arrow/)
1. [진리표와 증명방법](/posts/book-of-proof-topic-2-2-table-and-proof/)
1. [유계와 연속, 옮기고 부정하기](/posts/book-of-proof-topic-2-3-continuity-bounded/)
1. **긍정, 부정, 소거로 증명하기 (이 글)**
1. [결국 “문해력” 문제](/posts/book-of-proof-topic-2-5-literacy/)

세 규칙은 Richard Hammack, [Book of Proof](https://richardhammack.github.io/BookOfProof/) 3판(2018)의 2.11절, 증명의 틀은 4.3절과 5.1절을 따랐다. 원서는 CC BY-NC-ND 4.0으로 공개되어 있다.
{: .mn-source }
