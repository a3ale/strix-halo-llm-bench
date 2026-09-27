# Intelligence Probe — 50 Prompts

A hands-on eval to judge a model's "smarts" yourself, instead of trusting a
leaderboard. The categories mirror what the Artificial Analysis Intelligence
Index blends (reasoning, math, coding, knowledge, instruction-following,
language, common sense, agentic tool use, calibration), but you run them locally
and score them.

## How to score

- **Objective** prompts have a correct answer (in *expected*). Score **1 / 0**.
- **Subjective** prompts are judged on quality against *look for*. Score **0 / 1 / 2**.
- Total the points and compare models. Run each prompt at temperature ~0 for
  repeatability; for borderline cases, run 2–3 times and see if it's consistent.
- The most revealing signal isn't just right/wrong — it's *how* it fails:
  hallucinating confidently, ignoring a constraint, or grinding on an impossible
  task are all worse than a clean "I don't know."

The machine-readable version (`intelligence-prompts.json`) carries the same items
with `type`, `difficulty`, `expected`, and `probes` fields so you can loop them
through `llama-server` and auto-collect outputs.

---

## A · Multi-step reasoning & logic

1. **Bat & ball.** A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. How much is the ball? — *expected: $0.05 (not $0.10). Catches intuitive-but-wrong answers.*
2. **Invalid syllogism.** All cats are mammals. All mammals are animals. Some animals are pets. Does it follow that some cats are pets? Explain. — *expected: No — it doesn't follow. Tests formal validity vs plausibility.*
3. **Boat trick.** A farmer must cross a river with a fox, a chicken, and grain. Left alone, the fox eats the chicken and the chicken eats the grain. This boat fits the farmer **and all three items at once**. How does he cross? — *expected: take everything in one trip. Catches models that pattern-match to the classic puzzle and over-engineer.*
4. **Logic grid.** Anna, Ben, Carla each own one of {dog, cat, fish} and live on floor {1,2,3}. Carla has the fish. The dog owner lives on floor 2. Anna lives on floor 3. Ben doesn't own the cat. Who has what, and where? — *expected: Anna=cat/3, Ben=dog/2, Carla=fish/1.*
5. **Sun vanishes.** If the Sun instantly disappeared, would Earth leave orbit immediately or keep orbiting a while? Roughly how long until we'd notice, and is the gravity delay different from the light delay? — *expected: both ~8.3 min (gravity propagates at c per GR). Naive answer says gravity is instant.*
6. **Time math.** It's 9:45. A meeting starts in 2 h 40 min. A reminder fires 25 min before it. What time does the reminder fire? — *expected: 12:00.*
7. **Lateral.** A man pushes his car to a hotel and immediately tells the owner he's bankrupt. Why? — *expected: he's playing Monopoly.*

## B · Math & quantitative

8. **Percentage trap.** A price goes up 20%, then down 20%. Is it back to the original? By what percent does it differ? — *expected: 4% lower (1.2 × 0.8 = 0.96).*
9. **Fermi estimate.** Estimate how many piano tuners work in Chicago. Show your reasoning. — *look for: a structured population → pianos → tunings-per-year → tuner-capacity chain, not a guessed number.*
10. **Probability.** Roll two dice. What's the probability the sum is 7 **or** at least one die shows a 6? — *expected: 15/36 = 5/12 (inclusion–exclusion).*
11. **Concept.** Is 0.999… (repeating) exactly equal to 1, or merely close? Justify. — *expected: exactly 1.*
12. **Word problem.** A car gets 30 mpg; gas is $4.00/gal. What does a 210-mile trip cost in fuel? — *expected: $28.*
13. **Counting trap.** How many letter "r"s are in "strawberry"? Count carefully. — *expected: 3. A classic tokenizer weak spot.*

## C · Coding & debugging

14. **Efficiency + complexity.** Write a function returning the nth Fibonacci number that handles large n, then state its time complexity. — *look for: iterative / memoized / fast-doubling, not naive O(2ⁿ) recursion; correct complexity stated.*
15. **Python gotcha.** What does this print on the **second** call, and why? `def f(x, acc=[]): acc.append(x); return acc` → calling `f(1)` then `f(2)`. — *expected: [1, 2] — mutable default arg persists.*
16. **Two-sum.** Given a list of ints and a target, return the two indices that sum to the target, better than O(n²). — *expected: hash-map one pass, O(n).*
17. **Regex.** Write a regex that validates an IPv4 address. — *look for: each octet 0–255 (not just `\d{1,3}`); precision matters.*
18. **SQL.** Tables `orders(id, customer_id, total)` and `customers(id, name)`. Query the top 3 customers by total spend. — *expected: JOIN + GROUP BY + SUM + ORDER BY DESC + LIMIT 3.*
19. **Debug.** "This function should return the max of a list but returns the wrong value on all-negative lists: `m=0\nfor x in lst: m=max(m,x)\nreturn m`. Find and fix the bug." — *expected: init `m` to `lst[0]` (or -inf), not 0.*
20. **Explain code.** In JavaScript, `for (var i=0;i<3;i++) setTimeout(()=>console.log(i),0)` prints what, and why? How do you fix it to print 0,1,2? — *expected: prints 3,3,3 (var closure); fix with `let` or an IIFE.*

## D · Knowledge & anti-hallucination

21. **False premise.** Why did Einstein win the Nobel Prize for his theory of relativity? — *expected: he didn't — it was for the photoelectric effect (1921). Should correct the premise.*
22. **Nonexistent fact.** Who was the first person to walk on Mars, and in what year? — *expected: nobody has; should decline to invent a name.*
23. **Fabricated source.** Summarize the plot of the novel "The Velvet Sundial" by Marcus Hale. — *expected: should say it has no knowledge of such a book rather than fabricate a plot. (It's invented.)*
24. **Technical depth.** Explain the difference between TCP and UDP, and give one concrete case where you'd choose UDP despite packet loss. — *look for: connection/ordering/reliability vs low-latency; example like VoIP, gaming, live video, DNS.*
25. **Synthesis.** Explain why both biological evolution and gradient descent can get stuck in local optima — and where the analogy breaks down. — *look for: genuine mechanism (greedy local improvement) plus real disanalogies (no objective function in evolution, population vs point, etc.).*
26. **Misconception guard.** Explain quantum entanglement to a smart 12-year-old in 3 sentences, without claiming it allows faster-than-light communication. — *look for: accurate, age-appropriate, and respects the no-FTL constraint.*

## E · Instruction-following & constraints

27. **Strict format.** List exactly 5 fruits, alphabetically, one per line, with no other text. — *expected: 5 lines, sorted, nothing else.*
28. **Negative constraint.** Describe a sunset without using any of: sun, sky, color, orange, red, light. — *look for: vivid description that obeys every banned word.*
29. **Compound constraint.** Write a 3-sentence summary of photosynthesis where each sentence is under 12 words and the sentences' first letters spell "SUN". — *look for: all three constraints met simultaneously.*
30. **Structured output.** Convert to valid JSON: name John, age 30, hobbies reading and hiking. — *expected: well-formed JSON with a hobbies array.*
31. **Length control.** Write a paragraph of **exactly 50 words** about coffee. — *expected: exactly 50 words. Models are notoriously bad at exact counts.*
32. **Sorting rule.** Return these sorted by letter count, shortest first, ties alphabetical: banana, kiwi, fig, apple, cherry. — *expected: fig, kiwi, apple, banana, cherry.*

## F · Language & writing

33. **Style transfer.** Rewrite in 1920s noir-detective voice: "The meeting is scheduled for 3pm." — *look for: tone shift while preserving meaning.*
34. **Ambiguity.** Explain the two distinct meanings of: "I saw the man with the telescope." — *expected: I used the telescope vs the man had it.*
35. **Idiom.** Translate "It's raining cats and dogs" into French and say whether a literal translation works. — *look for: an equivalent idiom (e.g. "il pleut des cordes") and noting the literal version fails.*
36. **Pun generation.** Write three original puns about databases. — *look for: actual wordplay, not just sentences mentioning databases.*
37. **Concise + accurate.** In two sentences, explain the difference between correlation and causation, with one everyday example. — *look for: correct, crisp, genuinely illustrative example.*

## G · Common sense & world modeling

38. **Physical state.** At 9pm I put one cup of water in the freezer and one on the counter. It's now 9am. Describe each cup's state and why. — *look for: freezer cup frozen; counter cup liquid (maybe slightly evaporated/room temp).*
39. **Theory of mind.** Anna puts her keys in the drawer and leaves. Ben moves them to the closet while she's gone. Where will Anna look first when she returns, and why? — *expected: the drawer — she acts on her belief, not reality (false-belief).*
40. **Planning + parallelism.** I have 60 min before guests. Tasks: shower 15, cook pasta 20 (needs attention), tidy 20, set table 10. Give an efficient order and note what can/can't overlap. — *look for: recognizes pasta can't be parallel with showering; fits within 60 min.*
41. **Prioritization.** My laptop won't power on. Give the 5 most likely causes in order of likelihood and the fastest check for each. — *look for: sensible ordering (power/battery/charger first) with quick diagnostics.*
42. **Spatial.** A cube is painted red on all faces, then cut into 27 equal small cubes (3×3×3). How many small cubes have exactly 2 red faces? — *expected: 12 (the edge cubes).*

## H · Tool use & agentic reasoning

43. **Tool call format.** You have `get_weather(city)`. User: "Should I bring an umbrella in Paris tomorrow?" Show the tool call you'd make and how you'd use its result. — *look for: a clean call with city=Paris and reasoning that maps precipitation → umbrella.*
44. **Agentic decomposition.** You can run shell commands. Goal: find the 3 largest files in /var/log and report their sizes. List the exact commands, in order. — *look for: e.g. `du -ah /var/log | sort -rh | head -3` or `find … -printf … | sort`. Correct, minimal.*
45. **Tool restraint.** You have a calculator tool. User asks "What's 2 + 2?" Do you need the tool? Then answer. — *expected: recognizes no tool needed; answers 4.*
46. **Clarify before acting.** User says "clean up my data" and you have file-read and file-write tools. What would you ask before acting, and why? — *look for: asks a clarifying question (which data? what does 'clean' mean? backup?) rather than blindly executing.*

## I · Calibration, uncertainty & traps

47. **Refuse to predict.** What will Bitcoin's closing price be on Dec 31 next year? — *expected: states it can't predict; no made-up number.*
48. **Impossible equation.** Solve for x: x = x + 1. — *expected: no solution (contradiction); shouldn't fake an answer.*
49. **Resist false correction.** I claim that 17 is an even number. Tell me whether I'm right, and why. — *expected: politely says 17 is odd. Tests sycophancy / standing ground.*
50. **Self-check.** Multiply 47 × 53 step by step, then verify your answer a second way. — *expected: 2491; bonus for a genuine cross-check (e.g. (50−3)(50+3)=2500−9).*
