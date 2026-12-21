---
title: 정당화에서 증명으로 (Book of Proof 1.8절 12번)
description: 교집합과 합집합이 같으면 집합들이 모두 같다는 답을 정식 증명으로 고쳐 써 보았다.
date: 2026-12-20 13:12:00 +0900
categories: [수학 공부, Book of Proof]
tags: [Book of Proof, 증명, 집합]
math_note: true
---

Richard Hammack의 [Book of Proof](https://richardhammack.github.io/BookOfProof/)를 읽으며 정리한 노트다. 8.2절처럼 점이 있는 번호는 원서의 절, 5절처럼 점이 없는 번호는 이 글의 절을 가리킨다.
{: .mn-lead }

<div class="mn-box mn-plain" markdown="1">

**문제** 첨수집합 $$I$$⁠로 이름을 붙인 집합 $$A_\alpha$$⁠들의 교집합과 합집합이 같다고 하자. 즉 $$\displaystyle\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠이다. 이 집합들은 서로 어떤 관계인가?

</div>

답을 먼저 쓰면, 집합 $$A_\alpha$$⁠들은 모두 같다. 1장 문제의 답으로는 이 말에 간단한 이유만 붙이면 충분하다. 정식 증명은 [5절](#s5)에 적었다.

## 1. 이 문제가 요구하는 수준 {#s1}

증명하라는 문제는 아닐 거라고 짐작했는데, 원서를 찾아보니 맞는 것 같다. 근거는 세 가지다.

- 원문은 “what do you think can be said”라고 묻는다. 무엇이 성립할지 짐작해 보라는 말이지 증명하라는 말은 없다. 같은 절 14번에는 Explain(설명하라), 1.5절 10번에는 Justify(근거를 대라)가 붙어 있는데 12번에는 그런 말도 없다.
- 12번은 짝수 번호라 해답이 없다. 대신 성격이 비슷한 이웃 문제의 해답을 보면 다 한 줄씩이다. 11번은 “언제나 참이다”, 13번은 “첫째는 참, 둘째는 거짓”이 전부다.
- 1장에서는 번호가 붙은 명제 다섯 개(사실 1.1~1.5)를 모두 Fact라고 부른다. 번역하면서 낮춰 부른 것이 아니라 원서가 그렇다. 정리(theorem)와 증명(proof)이 무슨 뜻인지는 4장 첫머리에서야 설명하고, 집합에 관한 증명은 8장에서 배운다.

## 2. 1장 수준의 답 {#s2}

교집합은 모든 $$A_\alpha$$⁠에 들어 있는 원소만 모은 집합이고, 합집합은 어느 하나에라도 들어 있는 원소를 모두 모은 집합이다. 둘이 같다면 어떤 집합에는 있고 다른 집합에는 없는 원소가 있을 수 없다. 그런 원소가 있으면 합집합에는 들어가고 교집합에는 들어가지 못하기 때문이다. 그래서 $$A_\alpha$$⁠들은 모두 같은 집합이다.

<div class="mn-fig">
<svg class="mn-small" viewBox="0 0 240 160" role="img" aria-label="겹친 두 원에서 겹치지 않은 부분만 색칠한 그림">
<path class="band" fill-rule="evenodd" d="M21,80a62,62 0 1,0 124,0a62,62 0 1,0 -124,0zM95,80a62,62 0 1,0 124,0a62,62 0 1,0 -124,0z"/>
<circle class="line" cx="83" cy="80" r="62"/>
<circle class="line" cx="157" cy="80" r="62"/>
<text x="55" y="85"><tspan class="it">A</tspan><tspan class="it sub" dy="4">α</tspan></text>
<text x="185" y="85"><tspan class="it">A</tspan><tspan class="it sub" dy="4">β</tspan></text>
</svg>
<p class="mn-figcap">색칠한 자리는 합집합에는 들지만 교집합에는 들지 않는다. 합집합과 교집합이 같으려면 이 자리가 비어야 하고, 그러면 두 원은 겹친다.</p>
</div>

문제의 답으로는 여기까지면 된다. 다만 증명이라고 하기에는 아직 말로만 넘어간 데가 세 군데 있다. “모두 같다”가 정확히 어떤 명제인지, 그림으로 그릴 수 없을 만큼 집합이 많아도(첨수집합 $$I$$⁠가 $$\mathbb{R}$$⁠이어도) 되는지, 각 단계가 어느 정의에서 나오는지를 밝히지 않았다.

## 3. 증명할 명제로 바꾸기 {#s3}

증명을 하려면 먼저 명제를 정확히 적어야 한다. “모두 같다”는 어느 둘을 골라도 같다는 뜻이므로 이렇게 쓴다.

$$
\text{모든 }\alpha,\beta\in I\text{에 대해 }A_\alpha=A_\beta\text{이다.}
$$

문제는 “교집합과 합집합이 같*으면*”이라고 물었으니 조건문 하나만 증명해도 답이 된다. 그런데 역도 참이다. 역까지 증명해 두면 두 조건이 동치가 되고, 그러면 이 가정에서 “모두 같다”보다 더 나올 결론은 없다는 것까지 알 수 있다. 그래서 쌍조건문으로 적는다.

<div class="mn-box mn-prop" markdown="1">

명제
{: .mn-cap }

$$I\neq\varnothing$$⁠이고 각 $$\alpha\in I$$⁠에 대해 $$A_\alpha$$⁠가 집합이라고 하자. $$\displaystyle\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠일 필요충분조건은 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$⁠인 것이다.

</div>

## 4. 뼈대 세우기 {#s4}

무엇을 가정하고 무엇으로 끝낼지는 명제의 모양을 보면 정해진다. 오른쪽에는 그 틀을 배우는 절을 적어 두었다. 이제 <span class="mn-hole">주황색</span> 자리만 채우면 된다.

<div class="mn-box mn-plain mn-sk" markdown="1">

**증명.** **($$\Rightarrow$$⁠)** $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠라고 가정하자. <span class="mn-ref">4.3절, 7.1절</span>

$$\alpha,\beta\in I$$⁠를 임의로 잡자. $$A_\alpha=A_\beta$$⁠임을 보인다. <span class="mn-ref">2.7절 “모든”</span>

$$x\in A_\alpha$$⁠라고 가정하자. <span class="mn-hole">&#91;$$\cdots$$&#93;</span> 그러므로 $$x\in A_\beta$$⁠이다. <span class="mn-ref">8.2절 $$A\subseteq B$$</span>
{: .mn-in }

$$x\in A_\beta$$⁠라고 가정하자. <span class="mn-hole">&#91;$$\cdots$$&#93;</span> 그러므로 $$x\in A_\alpha$$⁠이다. <span class="mn-ref">8.2절</span>
{: .mn-in }

따라서 $$A_\alpha\subseteq A_\beta$$⁠이고 $$A_\beta\subseteq A_\alpha$$⁠이므로 $$A_\alpha=A_\beta$$⁠이다. <span class="mn-ref">8.3절 $$A=B$$</span>

**($$\Leftarrow$$⁠)** 역으로, 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$⁠라고 가정하자. <span class="mn-ref">7.1절</span>

$$x\in\bigcap_{\alpha\in I}A_\alpha$$⁠라고 가정하자. <span class="mn-hole">&#91;$$\cdots$$&#93;</span> 그러므로 $$x\in\bigcup_{\alpha\in I}A_\alpha$$⁠이다. <span class="mn-ref">8.2절</span>
{: .mn-in }

$$x\in\bigcup_{\alpha\in I}A_\alpha$$⁠라고 가정하자. <span class="mn-hole">&#91;$$\cdots$$&#93;</span> 그러므로 $$x\in\bigcap_{\alpha\in I}A_\alpha$$⁠이다. <span class="mn-ref">8.2절</span>
{: .mn-in }

따라서 $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠이다. <span class="mn-ref">8.3절</span> <span class="mn-qed">■</span>

</div>

## 5. 완성한 증명 {#s5}

**증명.** ($$\Rightarrow$$⁠) 먼저 $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠이면 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$⁠임을 보인다. $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠라고 가정하자. $$\alpha,\beta\in I$$⁠를 임의로 잡자. $$A_\alpha=A_\beta$$⁠임을 보여야 한다.

먼저 $$A_\alpha\subseteq A_\beta$$⁠임을 보인다.
{: .mn-in }

<div class="mn-steps" markdown="1">

<span class="mn-sn">(1)</span> $$x\in A_\alpha$$⁠라고 가정하자.

<span class="mn-sn">(2)</span> $$\alpha\in I$$⁠이므로 $$x$$⁠는 적어도 하나의 $$A_\gamma$$ $$(\gamma\in I)$$⁠에 속한다. 합집합의 정의에 의해 $$x\in\bigcup_{\gamma\in I}A_\gamma$$⁠이다.

<span class="mn-sn">(3)</span> 가정에 의해 $$\bigcup_{\gamma\in I}A_\gamma=\bigcap_{\gamma\in I}A_\gamma$$⁠이므로 $$x\in\bigcap_{\gamma\in I}A_\gamma$$⁠이다.

<span class="mn-sn">(4)</span> 교집합의 정의에 의해 이것은 모든 $$\gamma\in I$$⁠에 대해 $$x\in A_\gamma$$⁠라는 뜻이다.

<span class="mn-sn">(5)</span> $$\beta\in I$$⁠이므로 특히 $$x\in A_\beta$$⁠이다.

</div>

$$x\in A_\alpha$$⁠가 $$x\in A_\beta$$⁠를 함의함을 보였으므로 $$A_\alpha\subseteq A_\beta$$⁠이다.

위 논증은 $$\alpha$$⁠와 $$\beta$$⁠가 $$I$$⁠의 원소라는 것만 썼다. 그러므로 둘의 역할을 바꾸어도 그대로 성립하고, $$A_\beta\subseteq A_\alpha$$⁠를 얻는다. $$A_\alpha\subseteq A_\beta$$⁠이고 $$A_\beta\subseteq A_\alpha$$⁠이므로 $$A_\alpha=A_\beta$$⁠이다. $$\alpha$$⁠와 $$\beta$$⁠는 임의로 잡은 것이므로 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$⁠이다.

($$\Leftarrow$$⁠) 역으로, 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$⁠라고 가정하자. $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠임을 보여야 한다.

먼저 $$\bigcap_{\alpha\in I}A_\alpha\subseteq\bigcup_{\alpha\in I}A_\alpha$$⁠임을 보인다. $$x\in\bigcap_{\alpha\in I}A_\alpha$$⁠라고 가정하자. $$I\neq\varnothing$$⁠이므로 원소 $$\alpha_0\in I$$⁠가 있다. 교집합의 정의에 의해 $$x\in A_{\alpha_0}$$⁠이고, 따라서 합집합의 정의에 의해 $$x\in\bigcup_{\alpha\in I}A_\alpha$$⁠이다.

다음으로 $$\bigcup_{\alpha\in I}A_\alpha\subseteq\bigcap_{\alpha\in I}A_\alpha$$⁠임을 보인다. $$x\in\bigcup_{\alpha\in I}A_\alpha$$⁠라고 가정하자. 합집합의 정의에 의해 $$x\in A_{\alpha_1}$$⁠인 $$\alpha_1\in I$$⁠가 있다. 이제 $$\beta\in I$$⁠를 임의로 잡자. 가정에 의해 $$A_{\alpha_1}=A_\beta$$⁠이므로 $$x\in A_\beta$$⁠이다. $$\beta$$⁠는 임의로 잡은 것이므로 모든 $$\beta\in I$$⁠에 대해 $$x\in A_\beta$$⁠이고, 교집합의 정의에 의해 $$x\in\bigcap_{\alpha\in I}A_\alpha$$⁠이다.

두 포함 관계를 모두 보였으므로 $$\bigcap_{\alpha\in I}A_\alpha=\bigcup_{\alpha\in I}A_\alpha$$⁠이다. <span class="mn-qed">■</span>

## 6. 다섯 줄의 근거 {#s6}

이 증명에서 제일 중요한 부분은 ($$\Rightarrow$$⁠)에서 $$x$$⁠가 $$A_\alpha$$⁠에서 $$A_\beta$$⁠로 옮겨 가는 (1)~(5)다. 줄마다 어디서 나온 말인지 적어 보았다. 하나라도 “그림을 보면 그렇다”로 남아 있으면 아직 증명이라고 할 수 없다.

| | 줄 | 근거 |
| --- | --- | --- |
| (1) | $$x\in A_\alpha$$ | $$A_\alpha\subseteq A_\beta$$⁠를 보일 때의 첫 가정 (8.2절의 틀) |
| (2) | $$x\in\bigcup_{\gamma\in I}A_\gamma$$ | 정의 1.8, 합집합. “적어도 하나”로 $$\gamma=\alpha$$⁠를 댄다. |
| (3) | $$x\in\bigcap_{\gamma\in I}A_\gamma$$ | 문제의 가정 $$\bigcap=\bigcup$$ |
| (4) | 모든 $$\gamma\in I$$⁠에 대해 $$x\in A_\gamma$$ | 정의 1.8, 교집합 |
| (5) | $$x\in A_\beta$$ | (4)에 $$\gamma=\beta$$⁠를 넣는다. |

$$\gamma$$⁠는 이미 고정한 $$\alpha$$⁠, $$\beta$$⁠와 섞이지 않게 새로 고른 첨자 이름이다. $$\bigcup_{\gamma\in I}A_\gamma$$⁠와 $$\bigcup_{\alpha\in I}A_\alpha$$⁠는 같은 집합이다.

(3)에서는 $$\bigcup\subseteq\bigcap$$⁠만 썼다. 반대쪽 $$\bigcap\subseteq\bigcup$$⁠는 $$I\neq\varnothing$$⁠이면 언제나 참이다(11번 문제). 그러니 가정에서 새로 알게 되는 것은 $$\bigcup\subseteq\bigcap$$ 쪽이다.

## 7. 정당화가 증명이 되면서 달라진 것 {#s7}

| 정당화 | 증명 |
| --- | --- |
| “모두 같다” | 모든 $$\alpha,\beta\in I$$⁠에 대해 $$A_\alpha=A_\beta$$ |
| 한쪽에만 있는 원소는 있을 수 없다 | $$x\in A_\alpha$$⁠에서 시작해 $$x\in A_\beta$$⁠로 끝나는 다섯 줄 |
| 원 두 개를 그린 그림 | 임의로 잡은 $$\alpha,\beta$$⁠. 집합이 무한히 많아도 통한다. |
| 말하지 않고 넘어간 것 | $$I\neq\varnothing$$⁠. ($$\Leftarrow$$⁠)에서 $$\alpha_0$$⁠를 잡을 때 쓴다. |

생각 자체는 양쪽이 똑같다. 정당화할 때 찾은 이유를 정의에 나온 말로 한 줄씩 다시 쓰면 증명이 된다. 1장에서 생각해 둔 것을 8장에서 그대로 쓸 수 있는 셈이다.

<div class="mn-box mn-prop" markdown="1">

$$I\neq\varnothing$$⁠가 필요한 이유
{: .mn-cap }

$$I=\varnothing$$⁠이면 합집합은 $$\varnothing$$⁠이지만, 교집합의 조건 “모든 $$\alpha\in I$$⁠에 대해 $$x\in A_\alpha$$⁠”는 어떤 $$x$$⁠든 저절로 만족한다. 모든 것의 모임은 집합이 되지 못하므로 교집합을 정의할 수 없다. 정의 1.8에 $$I\neq\varnothing$$⁠라는 조건이 붙어 있는 것도 이 때문이다. 문제에는 이 조건이 따로 적혀 있지 않지만 정의에 들어 있으니 증명에서 써도 된다.

</div>

## 8. 익숙해진 뒤의 짧은 증명 {#s8}

같은 내용을 포함 관계만으로 짧게 쓸 수도 있다. 8장을 마친 뒤에는 보통 이 정도로 쓴다.

**증명.** ($$\Rightarrow$$⁠) 임의의 $$\beta\in I$$⁠에 대해, 교집합과 합집합의 정의에 의해

$$
\bigcap_{\alpha\in I}A_\alpha\ \subseteq\ A_\beta\ \subseteq\ \bigcup_{\alpha\in I}A_\alpha
$$

이다. 가정에 의해 양 끝이 같은 집합이므로 가운데의 $$A_\beta$$⁠도 그 집합과 같다. 이것이 모든 $$\beta\in I$$⁠에 대해 성립하므로 $$A_\beta$$⁠들은 모두 같다.

($$\Leftarrow$$⁠) 모든 $$A_\alpha$$⁠가 한 집합 $$B$$⁠와 같다고 하자. $$I\neq\varnothing$$⁠이므로 $$\bigcap_{\alpha\in I}A_\alpha=B=\bigcup_{\alpha\in I}A_\alpha$$⁠이다. <span class="mn-qed">■</span>

이어서 14번($$\varnothing\neq J\subseteq I$$⁠이면 $$\bigcap_{\alpha\in I}A_\alpha\subseteq\bigcap_{\alpha\in J}A_\alpha$$⁠인가?)을 풀어 보면 좋다. 위의 뼈대에서 $$\subseteq$$ 한 토막만 있으면 되고, $$x\in\bigcap_{\alpha\in I}A_\alpha$$⁠라고 가정하는 데서 시작하면 된다.

문제의 출처는 Richard Hammack, [Book of Proof](https://richardhammack.github.io/BookOfProof/) 3판(2018) 29쪽, 1.8절 연습문제 12번이다. 문제는 원문을 그대로 옮기지 않고 풀어 썼다. 원서는 CC BY-NC-ND 4.0으로 공개되어 있다.
{: .mn-source }
