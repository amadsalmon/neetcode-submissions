# NeetCode Submissions

> **A [script](tools/build_readme.py) I set up maintains this repository automatically.** It sorts the problems by topic and difficulty, draws the charts from the git history, and rebuilds this README after every sync. NeetCode's GitHub Sync only pushes my submissions here. Please don't edit the README by hand: changes are overwritten.

Every submission is kept as it was submitted, retries included. Nothing is curated, so what you see is the actual working process.

## At a glance

- **168 problems**
- Data Structures & Algorithms: 163
- Design Patterns: 3
- SQL: 2
- Difficulty of the algorithm problems: 57 Easy, 65 Medium, 6 Hard, 35 not yet classified

![Problems solved per week](assets/solved-per-week.svg)

![Share of problems by topic](assets/topic-share.svg)

## How it's organized

```
Data Structures & Algorithms/<problem>/submission-N.py
Design Patterns/<pattern>/submission-N.py
SQL/<problem>/submission-N.sql
```

The number in a file name is NeetCode's own submission counter for that problem. Only the submissions that NeetCode syncs are saved here, so the numbers can have gaps.

## How this repository maintains itself

Each time I solve a problem and click "Submit", [NeetCode](https://neetcode.io) syncs the solution as a commit on this repository. Then a [GitHub Action](.github/workflows/readme.yml) runs the [script](tools/build_readme.py) after every push, and every Monday so the rolling charts stay current. The code, the topic and difficulty list, and the tests are in the [tools](tools) folder.

![How this repository maintains itself](assets/pipeline.svg)

## Highlights

**Hard problems**

- [find-median-in-a-data-stream](Data%20Structures%20%26%20Algorithms/find-median-in-a-data-stream): up to submission-3
- [median-of-two-sorted-arrays](Data%20Structures%20%26%20Algorithms/median-of-two-sorted-arrays): up to submission-0
- [merge-k-sorted-linked-lists](Data%20Structures%20%26%20Algorithms/merge-k-sorted-linked-lists): up to submission-2
- [minimum-window-with-characters](Data%20Structures%20%26%20Algorithms/minimum-window-with-characters): up to submission-15
- [sliding-window-maximum](Data%20Structures%20%26%20Algorithms/sliding-window-maximum): up to submission-0
- [trapping-rain-water](Data%20Structures%20%26%20Algorithms/trapping-rain-water): up to submission-0

**Longest runs**

- [permutation-string](Data%20Structures%20%26%20Algorithms/permutation-string): up to submission-17
- [insert-new-interval](Data%20Structures%20%26%20Algorithms/insert-new-interval): up to submission-16
- [minimum-window-with-characters](Data%20Structures%20%26%20Algorithms/minimum-window-with-characters): up to submission-15
- [sqrtx](Data%20Structures%20%26%20Algorithms/sqrtx): up to submission-10
- [combination-target-sum](Data%20Structures%20%26%20Algorithms/combination-target-sum): up to submission-9

## Problems

### Arrays & Hashing (19)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [concatenation-of-array](Data%20Structures%20%26%20Algorithms/concatenation-of-array) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/concatenation-of-array/submission-2.py) |
| [duplicate-integer](Data%20Structures%20%26%20Algorithms/duplicate-integer) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/duplicate-integer/submission-2.py) |
| [find-words-that-can-be-formed-by-characters](Data%20Structures%20%26%20Algorithms/find-words-that-can-be-formed-by-characters) | Easy | [submission-6](Data%20Structures%20%26%20Algorithms/find-words-that-can-be-formed-by-characters/submission-6.py) |
| [is-anagram](Data%20Structures%20%26%20Algorithms/is-anagram) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/is-anagram/submission-3.py) |
| [largest-3-same-digit-number-in-string](Data%20Structures%20%26%20Algorithms/largest-3-same-digit-number-in-string) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/largest-3-same-digit-number-in-string/submission-3.py) |
| [longest-common-prefix](Data%20Structures%20%26%20Algorithms/longest-common-prefix) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/longest-common-prefix/submission-0.py) |
| [majority-element](Data%20Structures%20%26%20Algorithms/majority-element) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/majority-element/submission-1.py) |
| [matrix-diagonal-sum](Data%20Structures%20%26%20Algorithms/matrix-diagonal-sum) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/matrix-diagonal-sum/submission-2.py) |
| [maximum-difference-between-even-and-odd-frequency-i](Data%20Structures%20%26%20Algorithms/maximum-difference-between-even-and-odd-frequency-i) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/maximum-difference-between-even-and-odd-frequency-i/submission-1.py) |
| [number-of-senior-citizens](Data%20Structures%20%26%20Algorithms/number-of-senior-citizens) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/number-of-senior-citizens/submission-0.py) |
| [replace-elements-with-greatest-element-on-right-side](Data%20Structures%20%26%20Algorithms/replace-elements-with-greatest-element-on-right-side) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/replace-elements-with-greatest-element-on-right-side/submission-2.py) |
| [transpose-matrix](Data%20Structures%20%26%20Algorithms/transpose-matrix) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/transpose-matrix/submission-1.py) |
| [two-integer-sum](Data%20Structures%20%26%20Algorithms/two-integer-sum) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/two-integer-sum/submission-1.py) |
| [anagram-groups](Data%20Structures%20%26%20Algorithms/anagram-groups) | Medium | [submission-6](Data%20Structures%20%26%20Algorithms/anagram-groups/submission-6.py) |
| [longest-consecutive-sequence](Data%20Structures%20%26%20Algorithms/longest-consecutive-sequence) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/longest-consecutive-sequence/submission-0.py) |
| [products-of-array-discluding-self](Data%20Structures%20%26%20Algorithms/products-of-array-discluding-self) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/products-of-array-discluding-self/submission-4.py) |
| [string-encode-and-decode](Data%20Structures%20%26%20Algorithms/string-encode-and-decode) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/string-encode-and-decode/submission-1.py) |
| [top-k-elements-in-list](Data%20Structures%20%26%20Algorithms/top-k-elements-in-list) | Medium | [submission-6](Data%20Structures%20%26%20Algorithms/top-k-elements-in-list/submission-6.py) |
| [valid-sudoku](Data%20Structures%20%26%20Algorithms/valid-sudoku) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/valid-sudoku/submission-3.py) |

### Two Pointers (9)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [is-palindrome](Data%20Structures%20%26%20Algorithms/is-palindrome) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/is-palindrome/submission-0.py) |
| [remove-element](Data%20Structures%20%26%20Algorithms/remove-element) | Easy | [submission-8](Data%20Structures%20%26%20Algorithms/remove-element/submission-8.py) |
| [reverse-string](Data%20Structures%20%26%20Algorithms/reverse-string) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/reverse-string/submission-0.py) |
| [valid-palindrome-ii](Data%20Structures%20%26%20Algorithms/valid-palindrome-ii) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/valid-palindrome-ii/submission-2.py) |
| [max-water-container](Data%20Structures%20%26%20Algorithms/max-water-container) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/max-water-container/submission-2.py) |
| [sort-colors](Data%20Structures%20%26%20Algorithms/sort-colors) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/sort-colors/submission-1.py) |
| [three-integer-sum](Data%20Structures%20%26%20Algorithms/three-integer-sum) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/three-integer-sum/submission-0.py) |
| [two-integer-sum-ii](Data%20Structures%20%26%20Algorithms/two-integer-sum-ii) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/two-integer-sum-ii/submission-4.py) |
| [trapping-rain-water](Data%20Structures%20%26%20Algorithms/trapping-rain-water) | Hard | [submission-0](Data%20Structures%20%26%20Algorithms/trapping-rain-water/submission-0.py) |

### Stack (8)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [baseball-game](Data%20Structures%20%26%20Algorithms/baseball-game) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/baseball-game/submission-1.py) |
| [make-the-string-great](Data%20Structures%20%26%20Algorithms/make-the-string-great) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/make-the-string-great/submission-4.py) |
| [number-of-students-unable-to-eat-lunch](Data%20Structures%20%26%20Algorithms/number-of-students-unable-to-eat-lunch) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/number-of-students-unable-to-eat-lunch/submission-0.py) |
| [validate-parentheses](Data%20Structures%20%26%20Algorithms/validate-parentheses) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/validate-parentheses/submission-4.py) |
| [car-fleet](Data%20Structures%20%26%20Algorithms/car-fleet) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/car-fleet/submission-0.py) |
| [daily-temperatures](Data%20Structures%20%26%20Algorithms/daily-temperatures) | Medium | [submission-5](Data%20Structures%20%26%20Algorithms/daily-temperatures/submission-5.py) |
| [evaluate-reverse-polish-notation](Data%20Structures%20%26%20Algorithms/evaluate-reverse-polish-notation) | Medium | [submission-8](Data%20Structures%20%26%20Algorithms/evaluate-reverse-polish-notation/submission-8.py) |
| [minimum-stack](Data%20Structures%20%26%20Algorithms/minimum-stack) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/minimum-stack/submission-2.py) |

### Binary Search (10)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [binary-search](Data%20Structures%20%26%20Algorithms/binary-search) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/binary-search/submission-4.py) |
| [search-insert-position](Data%20Structures%20%26%20Algorithms/search-insert-position) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/search-insert-position/submission-2.py) |
| [sqrtx](Data%20Structures%20%26%20Algorithms/sqrtx) | Easy | [submission-10](Data%20Structures%20%26%20Algorithms/sqrtx/submission-10.py) |
| [capacity-to-ship-packages-within-d-days](Data%20Structures%20%26%20Algorithms/capacity-to-ship-packages-within-d-days) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/capacity-to-ship-packages-within-d-days/submission-0.py) |
| [eating-bananas](Data%20Structures%20%26%20Algorithms/eating-bananas) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/eating-bananas/submission-0.py) |
| [find-k-closest-elements](Data%20Structures%20%26%20Algorithms/find-k-closest-elements) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/find-k-closest-elements/submission-0.py) |
| [find-minimum-in-rotated-sorted-array](Data%20Structures%20%26%20Algorithms/find-minimum-in-rotated-sorted-array) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/find-minimum-in-rotated-sorted-array/submission-0.py) |
| [search-2d-matrix](Data%20Structures%20%26%20Algorithms/search-2d-matrix) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/search-2d-matrix/submission-3.py) |
| [time-based-key-value-store](Data%20Structures%20%26%20Algorithms/time-based-key-value-store) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/time-based-key-value-store/submission-2.py) |
| [median-of-two-sorted-arrays](Data%20Structures%20%26%20Algorithms/median-of-two-sorted-arrays) | Hard | [submission-0](Data%20Structures%20%26%20Algorithms/median-of-two-sorted-arrays/submission-0.py) |

### Sliding Window (7)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [buy-and-sell-crypto](Data%20Structures%20%26%20Algorithms/buy-and-sell-crypto) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/buy-and-sell-crypto/submission-1.py) |
| [contains-duplicate-ii](Data%20Structures%20%26%20Algorithms/contains-duplicate-ii) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/contains-duplicate-ii/submission-0.py) |
| [longest-substring-without-duplicates](Data%20Structures%20%26%20Algorithms/longest-substring-without-duplicates) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/longest-substring-without-duplicates/submission-0.py) |
| [number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold](Data%20Structures%20%26%20Algorithms/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/submission-3.py) |
| [permutation-string](Data%20Structures%20%26%20Algorithms/permutation-string) | Medium | [submission-17](Data%20Structures%20%26%20Algorithms/permutation-string/submission-17.py) |
| [minimum-window-with-characters](Data%20Structures%20%26%20Algorithms/minimum-window-with-characters) | Hard | [submission-15](Data%20Structures%20%26%20Algorithms/minimum-window-with-characters/submission-15.py) |
| [sliding-window-maximum](Data%20Structures%20%26%20Algorithms/sliding-window-maximum) | Hard | [submission-0](Data%20Structures%20%26%20Algorithms/sliding-window-maximum/submission-0.py) |

### Linked List (9)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [linked-list-cycle-detection](Data%20Structures%20%26%20Algorithms/linked-list-cycle-detection) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/linked-list-cycle-detection/submission-4.py) |
| [merge-two-sorted-linked-lists](Data%20Structures%20%26%20Algorithms/merge-two-sorted-linked-lists) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/merge-two-sorted-linked-lists/submission-1.py) |
| [palindrome-linked-list](Data%20Structures%20%26%20Algorithms/palindrome-linked-list) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/palindrome-linked-list/submission-0.py) |
| [reverse-a-linked-list](Data%20Structures%20%26%20Algorithms/reverse-a-linked-list) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/reverse-a-linked-list/submission-3.py) |
| [add-two-numbers](Data%20Structures%20%26%20Algorithms/add-two-numbers) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/add-two-numbers/submission-4.py) |
| [lru-cache](Data%20Structures%20%26%20Algorithms/lru-cache) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/lru-cache/submission-4.py) |
| [reorder-linked-list](Data%20Structures%20%26%20Algorithms/reorder-linked-list) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/reorder-linked-list/submission-0.py) |
| [singlyLinkedList](Data%20Structures%20%26%20Algorithms/singlyLinkedList) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/singlyLinkedList/submission-1.py) |
| [merge-k-sorted-linked-lists](Data%20Structures%20%26%20Algorithms/merge-k-sorted-linked-lists) | Hard | [submission-2](Data%20Structures%20%26%20Algorithms/merge-k-sorted-linked-lists/submission-2.py) |

### Trees (11)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [balanced-binary-tree](Data%20Structures%20%26%20Algorithms/balanced-binary-tree) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/balanced-binary-tree/submission-0.py) |
| [binary-tree-diameter](Data%20Structures%20%26%20Algorithms/binary-tree-diameter) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/binary-tree-diameter/submission-1.py) |
| [binary-tree-preorder-traversal](Data%20Structures%20%26%20Algorithms/binary-tree-preorder-traversal) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/binary-tree-preorder-traversal/submission-1.py) |
| [depth-of-binary-tree](Data%20Structures%20%26%20Algorithms/depth-of-binary-tree) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/depth-of-binary-tree/submission-2.py) |
| [invert-a-binary-tree](Data%20Structures%20%26%20Algorithms/invert-a-binary-tree) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/invert-a-binary-tree/submission-3.py) |
| [merge-two-binary-trees](Data%20Structures%20%26%20Algorithms/merge-two-binary-trees) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/merge-two-binary-trees/submission-0.py) |
| [same-binary-tree](Data%20Structures%20%26%20Algorithms/same-binary-tree) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/same-binary-tree/submission-3.py) |
| [subtree-of-a-binary-tree](Data%20Structures%20%26%20Algorithms/subtree-of-a-binary-tree) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/subtree-of-a-binary-tree/submission-0.py) |
| [binary-tree-right-side-view](Data%20Structures%20%26%20Algorithms/binary-tree-right-side-view) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/binary-tree-right-side-view/submission-0.py) |
| [count-good-nodes-in-binary-tree](Data%20Structures%20%26%20Algorithms/count-good-nodes-in-binary-tree) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/count-good-nodes-in-binary-tree/submission-0.py) |
| [lowest-common-ancestor-in-binary-search-tree](Data%20Structures%20%26%20Algorithms/lowest-common-ancestor-in-binary-search-tree) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/lowest-common-ancestor-in-binary-search-tree/submission-2.py) |

### Heap / Priority Queue (9)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [final-array-state-after-k-multiplication-operations-i](Data%20Structures%20%26%20Algorithms/final-array-state-after-k-multiplication-operations-i) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/final-array-state-after-k-multiplication-operations-i/submission-4.py) |
| [kth-largest-integer-in-a-stream](Data%20Structures%20%26%20Algorithms/kth-largest-integer-in-a-stream) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/kth-largest-integer-in-a-stream/submission-4.py) |
| [last-stone-weight](Data%20Structures%20%26%20Algorithms/last-stone-weight) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/last-stone-weight/submission-4.py) |
| [car-pooling](Data%20Structures%20%26%20Algorithms/car-pooling) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/car-pooling/submission-2.py) |
| [k-closest-points-to-origin](Data%20Structures%20%26%20Algorithms/k-closest-points-to-origin) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/k-closest-points-to-origin/submission-2.py) |
| [kth-largest-element-in-an-array](Data%20Structures%20%26%20Algorithms/kth-largest-element-in-an-array) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/kth-largest-element-in-an-array/submission-0.py) |
| [single-threaded-cpu](Data%20Structures%20%26%20Algorithms/single-threaded-cpu) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/single-threaded-cpu/submission-1.py) |
| [task-scheduling](Data%20Structures%20%26%20Algorithms/task-scheduling) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/task-scheduling/submission-3.py) |
| [find-median-in-a-data-stream](Data%20Structures%20%26%20Algorithms/find-median-in-a-data-stream) | Hard | [submission-3](Data%20Structures%20%26%20Algorithms/find-median-in-a-data-stream/submission-3.py) |

### Backtracking (5)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [sum-of-all-subset-xor-totals](Data%20Structures%20%26%20Algorithms/sum-of-all-subset-xor-totals) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/sum-of-all-subset-xor-totals/submission-4.py) |
| [combination-target-sum](Data%20Structures%20%26%20Algorithms/combination-target-sum) | Medium | [submission-9](Data%20Structures%20%26%20Algorithms/combination-target-sum/submission-9.py) |
| [combinations-of-a-phone-number](Data%20Structures%20%26%20Algorithms/combinations-of-a-phone-number) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/combinations-of-a-phone-number/submission-0.py) |
| [search-for-word](Data%20Structures%20%26%20Algorithms/search-for-word) | Medium | [submission-6](Data%20Structures%20%26%20Algorithms/search-for-word/submission-6.py) |
| [subsets](Data%20Structures%20%26%20Algorithms/subsets) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/subsets/submission-2.py) |

### Tries (1)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [implement-prefix-tree](Data%20Structures%20%26%20Algorithms/implement-prefix-tree) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/implement-prefix-tree/submission-0.py) |

### Graphs (12)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [find-the-town-judge](Data%20Structures%20%26%20Algorithms/find-the-town-judge) | Easy | [submission-3](Data%20Structures%20%26%20Algorithms/find-the-town-judge/submission-3.py) |
| [island-perimeter](Data%20Structures%20%26%20Algorithms/island-perimeter) | Easy | [submission-6](Data%20Structures%20%26%20Algorithms/island-perimeter/submission-6.py) |
| [verifying-an-alien-dictionary](Data%20Structures%20%26%20Algorithms/verifying-an-alien-dictionary) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/verifying-an-alien-dictionary/submission-0.py) |
| [clone-graph](Data%20Structures%20%26%20Algorithms/clone-graph) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/clone-graph/submission-4.py) |
| [count-number-of-islands](Data%20Structures%20%26%20Algorithms/count-number-of-islands) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/count-number-of-islands/submission-0.py) |
| [course-schedule](Data%20Structures%20%26%20Algorithms/course-schedule) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/course-schedule/submission-1.py) |
| [islands-and-treasure](Data%20Structures%20%26%20Algorithms/islands-and-treasure) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/islands-and-treasure/submission-0.py) |
| [max-area-of-island](Data%20Structures%20%26%20Algorithms/max-area-of-island) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/max-area-of-island/submission-0.py) |
| [number-of-provinces](Data%20Structures%20%26%20Algorithms/number-of-provinces) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/number-of-provinces/submission-0.py) |
| [pacific-atlantic-water-flow](Data%20Structures%20%26%20Algorithms/pacific-atlantic-water-flow) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/pacific-atlantic-water-flow/submission-1.py) |
| [rotting-fruit](Data%20Structures%20%26%20Algorithms/rotting-fruit) | Medium | [submission-8](Data%20Structures%20%26%20Algorithms/rotting-fruit/submission-8.py) |
| [valid-tree](Data%20Structures%20%26%20Algorithms/valid-tree) | Medium | [submission-4](Data%20Structures%20%26%20Algorithms/valid-tree/submission-4.py) |

### Advanced Graphs (1)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [cheapest-flight-path](Data%20Structures%20%26%20Algorithms/cheapest-flight-path) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/cheapest-flight-path/submission-1.py) |

### Dynamic Programming (10)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [climbing-stairs](Data%20Structures%20%26%20Algorithms/climbing-stairs) | Easy | [submission-5](Data%20Structures%20%26%20Algorithms/climbing-stairs/submission-5.py) |
| [min-cost-climbing-stairs](Data%20Structures%20%26%20Algorithms/min-cost-climbing-stairs) | Easy | [submission-7](Data%20Structures%20%26%20Algorithms/min-cost-climbing-stairs/submission-7.py) |
| [n-th-tribonacci-number](Data%20Structures%20%26%20Algorithms/n-th-tribonacci-number) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/n-th-tribonacci-number/submission-1.py) |
| [coin-change](Data%20Structures%20%26%20Algorithms/coin-change) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/coin-change/submission-0.py) |
| [count-paths](Data%20Structures%20%26%20Algorithms/count-paths) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/count-paths/submission-3.py) |
| [decode-ways](Data%20Structures%20%26%20Algorithms/decode-ways) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/decode-ways/submission-0.py) |
| [house-robber](Data%20Structures%20%26%20Algorithms/house-robber) | Medium | [submission-6](Data%20Structures%20%26%20Algorithms/house-robber/submission-6.py) |
| [house-robber-ii](Data%20Structures%20%26%20Algorithms/house-robber-ii) | Medium | [submission-7](Data%20Structures%20%26%20Algorithms/house-robber-ii/submission-7.py) |
| [longest-palindromic-substring](Data%20Structures%20%26%20Algorithms/longest-palindromic-substring) | Medium | [submission-6](Data%20Structures%20%26%20Algorithms/longest-palindromic-substring/submission-6.py) |
| [palindromic-substrings](Data%20Structures%20%26%20Algorithms/palindromic-substrings) | Medium | [submission-3](Data%20Structures%20%26%20Algorithms/palindromic-substrings/submission-3.py) |

### Greedy (5)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [lemonade-change](Data%20Structures%20%26%20Algorithms/lemonade-change) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/lemonade-change/submission-0.py) |
| [gas-station](Data%20Structures%20%26%20Algorithms/gas-station) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/gas-station/submission-0.py) |
| [jump-game](Data%20Structures%20%26%20Algorithms/jump-game) | Medium | [submission-5](Data%20Structures%20%26%20Algorithms/jump-game/submission-5.py) |
| [maximum-subarray](Data%20Structures%20%26%20Algorithms/maximum-subarray) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/maximum-subarray/submission-0.py) |
| [merge-triplets-to-form-target](Data%20Structures%20%26%20Algorithms/merge-triplets-to-form-target) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/merge-triplets-to-form-target/submission-0.py) |

### Intervals (4)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [meeting-schedule](Data%20Structures%20%26%20Algorithms/meeting-schedule) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/meeting-schedule/submission-1.py) |
| [insert-new-interval](Data%20Structures%20%26%20Algorithms/insert-new-interval) | Medium | [submission-16](Data%20Structures%20%26%20Algorithms/insert-new-interval/submission-16.py) |
| [meeting-schedule-ii](Data%20Structures%20%26%20Algorithms/meeting-schedule-ii) | Medium | [submission-0](Data%20Structures%20%26%20Algorithms/meeting-schedule-ii/submission-0.py) |
| [merge-intervals](Data%20Structures%20%26%20Algorithms/merge-intervals) | Medium | [submission-1](Data%20Structures%20%26%20Algorithms/merge-intervals/submission-1.py) |

### Math & Geometry (3)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [palindrome-number](Data%20Structures%20%26%20Algorithms/palindrome-number) | Easy | [submission-2](Data%20Structures%20%26%20Algorithms/palindrome-number/submission-2.py) |
| [plus-one](Data%20Structures%20%26%20Algorithms/plus-one) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/plus-one/submission-0.py) |
| [reverse-integer](Data%20Structures%20%26%20Algorithms/reverse-integer) | Medium | [submission-2](Data%20Structures%20%26%20Algorithms/reverse-integer/submission-2.py) |

### Bit Manipulation (5)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [missing-number](Data%20Structures%20%26%20Algorithms/missing-number) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/missing-number/submission-1.py) |
| [number-of-one-bits](Data%20Structures%20%26%20Algorithms/number-of-one-bits) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/number-of-one-bits/submission-1.py) |
| [power-of-two](Data%20Structures%20%26%20Algorithms/power-of-two) | Easy | [submission-4](Data%20Structures%20%26%20Algorithms/power-of-two/submission-4.py) |
| [reverse-bits](Data%20Structures%20%26%20Algorithms/reverse-bits) | Easy | [submission-1](Data%20Structures%20%26%20Algorithms/reverse-bits/submission-1.py) |
| [single-number](Data%20Structures%20%26%20Algorithms/single-number) | Easy | [submission-0](Data%20Structures%20%26%20Algorithms/single-number/submission-0.py) |

### Design Patterns (3)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [adapter](Design%20Patterns/adapter) | - | [submission-0](Design%20Patterns/adapter/submission-0.py) |
| [factory](Design%20Patterns/factory) | - | [submission-0](Design%20Patterns/factory/submission-0.py) |
| [prototype](Design%20Patterns/prototype) | - | [submission-0](Design%20Patterns/prototype/submission-0.py) |

### SQL (2)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [sql-customers-with-positive-revenue](SQL/sql-customers-with-positive-revenue) | - | [submission-5](SQL/sql-customers-with-positive-revenue/submission-5.sql) |
| [sql-customers-without-orders](SQL/sql-customers-without-orders) | - | [submission-0](SQL/sql-customers-without-orders/submission-0.sql) |

### Uncategorized (35)

| Problem | Difficulty | Latest |
| --- | --- | --- |
| [accounts-merge](Data%20Structures%20%26%20Algorithms/accounts-merge) | - | [submission-2](Data%20Structures%20%26%20Algorithms/accounts-merge/submission-2.py) |
| [add-binary](Data%20Structures%20%26%20Algorithms/add-binary) | - | [submission-0](Data%20Structures%20%26%20Algorithms/add-binary/submission-0.py) |
| [binary-tree-inorder-traversal](Data%20Structures%20%26%20Algorithms/binary-tree-inorder-traversal) | - | [submission-1](Data%20Structures%20%26%20Algorithms/binary-tree-inorder-traversal/submission-1.py) |
| [binary-tree-postorder-traversal](Data%20Structures%20%26%20Algorithms/binary-tree-postorder-traversal) | - | [submission-1](Data%20Structures%20%26%20Algorithms/binary-tree-postorder-traversal/submission-1.py) |
| [buy-and-sell-crypto-with-cooldown](Data%20Structures%20%26%20Algorithms/buy-and-sell-crypto-with-cooldown) | - | [submission-2](Data%20Structures%20%26%20Algorithms/buy-and-sell-crypto-with-cooldown/submission-2.py) |
| [combination-target-sum-ii](Data%20Structures%20%26%20Algorithms/combination-target-sum-ii) | - | [submission-0](Data%20Structures%20%26%20Algorithms/combination-target-sum-ii/submission-0.py) |
| [course-schedule-ii](Data%20Structures%20%26%20Algorithms/course-schedule-ii) | - | [submission-2](Data%20Structures%20%26%20Algorithms/course-schedule-ii/submission-2.py) |
| [delete-node-in-a-bst](Data%20Structures%20%26%20Algorithms/delete-node-in-a-bst) | - | [submission-0](Data%20Structures%20%26%20Algorithms/delete-node-in-a-bst/submission-0.py) |
| [design-circular-queue](Data%20Structures%20%26%20Algorithms/design-circular-queue) | - | [submission-6](Data%20Structures%20%26%20Algorithms/design-circular-queue/submission-6.py) |
| [design-word-search-data-structure](Data%20Structures%20%26%20Algorithms/design-word-search-data-structure) | - | [submission-0](Data%20Structures%20%26%20Algorithms/design-word-search-data-structure/submission-0.py) |
| [edit-distance](Data%20Structures%20%26%20Algorithms/edit-distance) | - | [submission-1](Data%20Structures%20%26%20Algorithms/edit-distance/submission-1.py) |
| [find-duplicate-integer](Data%20Structures%20%26%20Algorithms/find-duplicate-integer) | - | [submission-0](Data%20Structures%20%26%20Algorithms/find-duplicate-integer/submission-0.py) |
| [find-target-in-rotated-sorted-array](Data%20Structures%20%26%20Algorithms/find-target-in-rotated-sorted-array) | - | [submission-1](Data%20Structures%20%26%20Algorithms/find-target-in-rotated-sorted-array/submission-1.py) |
| [generate-parentheses](Data%20Structures%20%26%20Algorithms/generate-parentheses) | - | [submission-1](Data%20Structures%20%26%20Algorithms/generate-parentheses/submission-1.py) |
| [guess-number-higher-or-lower](Data%20Structures%20%26%20Algorithms/guess-number-higher-or-lower) | - | [submission-0](Data%20Structures%20%26%20Algorithms/guess-number-higher-or-lower/submission-0.py) |
| [hand-of-straights](Data%20Structures%20%26%20Algorithms/hand-of-straights) | - | [submission-2](Data%20Structures%20%26%20Algorithms/hand-of-straights/submission-2.py) |
| [insert-into-a-binary-search-tree](Data%20Structures%20%26%20Algorithms/insert-into-a-binary-search-tree) | - | [submission-1](Data%20Structures%20%26%20Algorithms/insert-into-a-binary-search-tree/submission-1.py) |
| [level-order-traversal-of-binary-tree](Data%20Structures%20%26%20Algorithms/level-order-traversal-of-binary-tree) | - | [submission-0](Data%20Structures%20%26%20Algorithms/level-order-traversal-of-binary-tree/submission-0.py) |
| [longest-common-subsequence](Data%20Structures%20%26%20Algorithms/longest-common-subsequence) | - | [submission-1](Data%20Structures%20%26%20Algorithms/longest-common-subsequence/submission-1.py) |
| [longest-increasing-subsequence](Data%20Structures%20%26%20Algorithms/longest-increasing-subsequence) | - | [submission-2](Data%20Structures%20%26%20Algorithms/longest-increasing-subsequence/submission-2.py) |
| [majority-element-ii](Data%20Structures%20%26%20Algorithms/majority-element-ii) | - | [submission-0](Data%20Structures%20%26%20Algorithms/majority-element-ii/submission-0.py) |
| [maximum-ascending-subarray-sum](Data%20Structures%20%26%20Algorithms/maximum-ascending-subarray-sum) | - | [submission-1](Data%20Structures%20%26%20Algorithms/maximum-ascending-subarray-sum/submission-1.py) |
| [maximum-product-subarray](Data%20Structures%20%26%20Algorithms/maximum-product-subarray) | - | [submission-2](Data%20Structures%20%26%20Algorithms/maximum-product-subarray/submission-2.py) |
| [merge-sorted-array](Data%20Structures%20%26%20Algorithms/merge-sorted-array) | - | [submission-1](Data%20Structures%20%26%20Algorithms/merge-sorted-array/submission-1.py) |
| [minimum-path-sum](Data%20Structures%20%26%20Algorithms/minimum-path-sum) | - | [submission-0](Data%20Structures%20%26%20Algorithms/minimum-path-sum/submission-0.py) |
| [minimum-size-subarray-sum](Data%20Structures%20%26%20Algorithms/minimum-size-subarray-sum) | - | [submission-3](Data%20Structures%20%26%20Algorithms/minimum-size-subarray-sum/submission-3.py) |
| [multiply-strings](Data%20Structures%20%26%20Algorithms/multiply-strings) | - | [submission-0](Data%20Structures%20%26%20Algorithms/multiply-strings/submission-0.py) |
| [online-stock-span](Data%20Structures%20%26%20Algorithms/online-stock-span) | - | [submission-0](Data%20Structures%20%26%20Algorithms/online-stock-span/submission-0.py) |
| [open-the-lock](Data%20Structures%20%26%20Algorithms/open-the-lock) | - | [submission-2](Data%20Structures%20%26%20Algorithms/open-the-lock/submission-2.py) |
| [partition-equal-subset-sum](Data%20Structures%20%26%20Algorithms/partition-equal-subset-sum) | - | [submission-1](Data%20Structures%20%26%20Algorithms/partition-equal-subset-sum/submission-1.py) |
| [permutations](Data%20Structures%20%26%20Algorithms/permutations) | - | [submission-0](Data%20Structures%20%26%20Algorithms/permutations/submission-0.py) |
| [subarray-sum-equals-k](Data%20Structures%20%26%20Algorithms/subarray-sum-equals-k) | - | [submission-1](Data%20Structures%20%26%20Algorithms/subarray-sum-equals-k/submission-1.py) |
| [subsets-ii](Data%20Structures%20%26%20Algorithms/subsets-ii) | - | [submission-0](Data%20Structures%20%26%20Algorithms/subsets-ii/submission-0.py) |
| [unique-paths-ii](Data%20Structures%20%26%20Algorithms/unique-paths-ii) | - | [submission-0](Data%20Structures%20%26%20Algorithms/unique-paths-ii/submission-0.py) |
| [word-break](Data%20Structures%20%26%20Algorithms/word-break) | - | [submission-1](Data%20Structures%20%26%20Algorithms/word-break/submission-1.py) |

---

<sub>Synced automatically from [NeetCode.io](https://neetcode.io) via GitHub Sync. This README is generated automatically.</sub>
