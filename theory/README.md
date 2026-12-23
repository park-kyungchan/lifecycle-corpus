# theory/: notes on why a child fails at an item

Class `theory note` (contract `specs/theory.md`): each file is a text a model wrote over one confirmed reference.
A note gives a reason for a choice, cited as `theory/<file>.md:a-b` together with its `reference`.
It is never proof of what the work says, since this corpus holds no copy of the works.
The authors, the year, the title and the journal or publisher of each work were named alike by models of two families that did not see each other's answer; the content of a note rests on its `author_model` alone.
Search: `python3 -I -B tools/find.py --scan --root theory <words>`, the words not quoted, since a quoted argument is one phrase; for example `python3 -I -B tools/find.py --scan --root theory child compares fractions by the size of the denominator`.

| File | Theory | Questions |
| --- | --- | --- |
| [conceptual-change-rational-density.md](conceptual-change-rational-density.md) | Conceptual change approach to rational numbers (density) | 14, 15 |
| [fraction-order-and-equivalence.md](fraction-order-and-equivalence.md) | Children's strategies for fraction order and equivalence | 4, 7, 13 |
| [fraction-schemes-reorganization.md](fraction-schemes-reorganization.md) | Fraction schemes and the reorganization hypothesis | 2, 3, 5 |
| [implicit-models-of-multiplication.md](implicit-models-of-multiplication.md) | Implicit (primitive) models of multiplication and division | 18 |
| [integrated-theory-of-numerical-development.md](integrated-theory-of-numerical-development.md) | Integrated theory of numerical development | 4, 7, 14, 15 |
| [measurement-conservation-and-transitivity.md](measurement-conservation-and-transitivity.md) | Piagetian theory of measurement: conservation and transitivity | 10, 17 |
| [measurement-foundations.md](measurement-foundations.md) | Conceptual foundations of measurement (unit, iteration, scale) | 8, 9 |
| [multiplicative-structures.md](multiplicative-structures.md) | Multiplicative structures (conceptual field theory) | 12, 18 |
| [rational-number-subconstructs.md](rational-number-subconstructs.md) | Rational number subconstructs (part-whole, quotient, measure, ratio, operator) | 1, 2, 5 |
| [reversibility-of-mental-processes.md](reversibility-of-mental-processes.md) | Reversibility of mental processes (Krutetskii) | 5, 16 |
| [semiotic-representation-registers.md](semiotic-representation-registers.md) | Registers of semiotic representation | 3, 11, 15 |
| [van-hiele-levels.md](van-hiele-levels.md) | Van Hiele levels of geometric thinking | 17 |
| [whole-number-bias.md](whole-number-bias.md) | Whole number bias (natural number bias) | 1, 13, 15 |

## The questions

Each number is an idea of a selection of items for a grade-3 mathematics exam, never the text of an item.
No note answers question 6: a choice made for it has no support here.

1. Names a part of a set as a fraction when the size of the group changes; trap: the group size taken as denominator.
2. Builds a non-unit fraction of a quantity from the unit fraction.
3. Converts improper fractions and mixed numbers both ways and finds a wrong conversion.
4. Brings mixed numbers and improper fractions to one form before ordering them.
5. Finds the whole from a known part (reverses 'fraction of').
6. Lists all fractions that satisfy a condition, case by case, without gap or repeat.
7. Turns a condition on a fraction into a range of numerators; trap: the boundary value.
8. Unifies units before comparing capacities.
9. Reads two scales whose graduations differ; trap: counting marks instead of values.
10. Compares weights through a common object (transitivity, chained substitution).
11. Redraws a picture graph with another unit while the quantity stays the same.
12. Infers the value of the picture unit from a total.
13. Compares fractions by making numerators equal.
14. Finds fractions between two fractions (density).
15. Compares a fraction and a decimal across notations.
16. Undoes a wrong operation to find the unknown number.
17. Finds the area of a trapezoid by composing and taking apart figures.
18. Judges a product before calculating when the multiplier is below 1; misconception: multiplication makes bigger.
