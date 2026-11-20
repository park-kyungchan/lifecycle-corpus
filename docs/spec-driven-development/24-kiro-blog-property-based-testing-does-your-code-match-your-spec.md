---
title: "Does your code match your spec?"
source_url: "https://kiro.dev/blog/property-based-testing/"
publisher: "Kiro (AWS), blog; Aaron Eline, Applied Science"
date_published: "2025-11-17"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; the site navigation, the 'Back to all posts' link, the 'Share' control, the previous/next post links, the footer lists and the sign-in bar removed; nothing rewritten. Fetched with Scrapling extract fetch --network-idle --wait 6000 (plain get left the code samples as 'Loading code example...') --ai-targeted."
---

# Does your code match your spec?

Does your code match your spec?
===============================

Measure “correctness” with property-based testing

[![](/images/authors/aaron-eline.jpg?h=c044f2d5)

Aaron Eline

Applied Science](https://github.com/aaronjeline)

The importance of specification
-------------------------------

Kiro is an agentic IDE that introduced Spec Driven Development (SDD) when it launched in July. With SDD, Kiro’s agent writes a full specification of your software before writing any code. This allows you to iterate with the agent and check that you have fully captured your application’s requirements before you develop it. Kiro then translates your requirements document into an “executable specification” that it then uses to check if the generated code adheres to the specification. Kiro uses these executable specifications to test your program, using a technique called property-based testing, which we believe is more effective at finding bugs.

From requirements to properties
-------------------------------

When using Kiro, it will generate some code starting from a spec. How do we know the code really does what the spec says it should do? Kiro and other GenAI code generation tools have been using automatically generated unit tests to help answer this question. Kiro generates unit tests along with the code, and makes sure the code passes them. But there is a chicken-and-egg problem. How do we know the unit tests capture the behavior given in the specification? We need to look at each test and figure out 1/ which specification requirement(s) the test may apply to, and 2/ whether the prescribed behavior in the test matches the specification. Both steps can be tedious and error prone.

As it turns out, we can do better in some cases by using *property*-based tests, rather than unit tests. Unit tests are essentially “example-based” tests, comprised of single input/output pairs. Each one asserts that on a specific example, your system behaves a certain way. In contrast, a property-based test (or simply, *property test*) tests that *property* is true of the system’s behavior, which is to say that it holds for a large (potentially infinite) range of inputs. It’s this universality that gives property tests their power. Given some property tests, we randomly generate many inputs in order to test them. If the property test ever returns false, we’ve found a counter-example that breaks the property. This likely represents a bug in the program under test (but it could also be a bug in property definition, or in the original specification, which is also useful to find). Kiro can use this example to fix the code until it gets it right.

Property-based testing was invented more than two decades ago for the Haskell programming language in a framework called QuickCheck. It has grown and matured over time. Property tests are a great match for specification-driven development, as done by Kiro, because specification requirements are oftentimes directly expressing properties, and these properties can be tested using property-based tests. In a sense, properties are another representation of (parts of) your specification. With property-based tests, we have an “executable specification” — in other words: a version of the specification that we can run. The executable specification comprising of property-based tests is easily linked to the textual requirements, thus giving us confidence that as long as the property tests pass, our code is doing what the requirements say that it should.

### Example

As an example, let’s imagine we’re writing a small traffic light simulator in Python. Kiro will create a specification with a Requirements document comprised of Acceptance Criteria. One of the Acceptance Criteria might look like this:

```
2.3. WHILE the Traffic Control System is operating, THE Control Module SHALL maintain the invariant that at most one direction displays green
```

This criterion is expressing an important condition for a traffic light: that *no two directions are ever green at the same time.* Here’s this Acceptance Criterion transformed into a textual property.

```
Property: Safety invariant - at most one green signal



*For any* sequence of operations (state transitions,



emergency mode activation, timing updates),



at every point in time, at most one direction should have a green signal



**Validates: Requirements 2.3**
```

Notice that this property starts with the words “for any”. This is a property because it is talking about a range of inputs and behaviors, not a description of how a single example input should be processed. Kiro takes this property text and reifies it into a property-based test, i.e., an *executable specification*. Kiro connects the two, by letting us navigate directly from our textual specification to the test that checks this property.

![Property 2: Safety invariant showing that at most one direction should have a green signal at any time](https://kiro.dev/images/blogs/property-based-testing/property.png?h=c8385911)

Kiro translates textual properties into property-based tests written using a framework called [Hypothesis](https://hypothesis.readthedocs.io/en/latest/), which we see more about later. The code for our traffic light property is given below. We can read this code and see that it does in fact check the property we care about. It first checks that we are starting in a nominal state. Then it iterates through each operation in the schedule of operations, applies them, and checks that we only ever see one green light.

```
def test_safety_invariant_at_most_one_green(



timing_config: TimingConfig,



operations: list



):



"""Feature: traffic-control-system, Property 2: Safety invariant - at most one green signal



Validates: Requirements 2.3



"""



# Create state manager and control module



state_manager = SignalStateManager(timing_config)



control_module = ControlModule(state_manager)



# Verify initial state (all red) satisfies safety



assert control_module.validate_safety(), "Initial state should be safe"



# Execute each operation and verify safety after each one



for operation in operations:



op_type = operation[0]



if op_type == 'transition':



_, direction, state = operation



control_module.request_transition(direction, state)



elif op_type == 'emergency_activate':



_, direction = operation



control_module.activate_emergency_mode(direction)



elif op_type == 'emergency_deactivate':



control_module.deactivate_emergency_mode()



# After every operation, verify safety invariant



all_states = state_manager.get_all_states()



green_count = sum(1 for state in all_states.values() if state == SignalState.GREEN)



assert green_count <= 1, (



f"Safety violation: {green_count} green signals after operation {operation}. "



f"States: {all_states}"



)
```

The thing that is great about this property test is that it directly tests the requirement we started from. This means that if we use sufficiently many inputs, we get confidence that the requirement is satisfied. More importantly, the corollary also holds: The program is *incorrect* if there exists an input that causes this function to fail. Kiro will make great use of this fact.

A key part of property testing to randomly generate a diverse range of inputs with which to execute a property test. In our example, the key input is the `list` of operations passed to `test_safety_invariant_at_most_one_green`. We will discuss input generation in the context of this example in the next section. Automated input generation provides a key advantage over unit testing. Whenever someone writes unit tests (whether a model or a human) they will try to account for edge cases, **but they are limited by their own internal biases**. By utilizing random generation, we can often uncover edge cases and interactions between components that are often missed.

### Shapes of properties

The program correctness literature finds that there are common “shapes” of properties that tend to show up. Kiro is aware of these shapes, and looks for them when generating properties. For instance, a common property of data structures, like binary search trees, is that they maintain some runtime invariant. We can write a property to validate that individual operations maintain the invariant.

```
# Insertion should maintain the BST property



def bst_insert(tree, input):



if is_bst(tree):



tree.insert(input)



assert is_bst(tree), "Tree should still be a BST"



assert tree.contains(input), "Tree should now contain the input"
```

Another common property shape is the “round trip”, in which some sequence of operations gets you back the value you started with. This property is especially useful for parsers and serializers.

```
# A property that you almost always want to hold for parsers



# pretty printing, then parsing again, should give you the same expression



def parser_correctness(expression):



assert parse(pretty_print(expression)) == expression
```

Oftentimes for web APIs, we want delete operations to be "idempotent", meaning that repeating an action twice has the same effect as doing it once.

```
def delete_idempotence(orders_list, order_id):



if order_id in orders_list:



assert orders_list.delete(order_id) == orders_list.delete(order_id).delete(order_id)
```

For more information on designing properties yourself, we’d recommend the following blog post: [Choosing Properties for Property-Based Testing](https://fsharpforfunandprofit.com/posts/property-based-testing-2/), and the [How To Specify it](https://research.chalmers.se/publication/517894/file/517894_Fulltext.pdf) [PDF] papers.

Testing properties with input generators
----------------------------------------

In order to test properties, we need concrete input values. In order to get many (hundreds) of diverse values, and reduce the impact of bias, PBT frameworks use “generators” which are functions that take some kind of randomness and produce input values of a specific type. Users of property-based testing frameworks specify which input generators to use when executing particular property tests. Kiro does that for us for the property tests it generates.
PBT frameworks such as Hypothesis ship with a bunch of generators for common types that you can use as building blocks to create more complex generators. The Hypothesis framework calls its generators *strategies*, and often stores strategies in the variable `st`. Here are some example strategies for generating integers.

```
>>> from hypothesis import strategies as st



>>> st.integers().example()



-43489276822011488813107857396380363774



>>> st.integers().example()



1944533851



>>> st.integers().example()



3



>>> st.integers().example()



-6029



>>> st.integers().example()



-3157022535735084108



>>> st.integers(1,500).example()



271



>>> st.integers(1,500).example()



18



>>> st.integers(1,500).example()



20



>>> st.integers(1,500).example()



350



>>> st.integers(1,500).example()



89
```

Hypothesis also ships with more complicated strategies for bespoke datatypes.

```
>>> st.emails().example()



'^3l@s.K.sM'



>>> st.emails().example()



'~g0}XGSf|m$6wOgvEI`e~8h@Z.roDeO'



>>> st.uuids().example()



UUID('ff1fe0e9-c9a7-324d-f04d-c6f7c3fa4059')



>>> st.uuids().example()



UUID('156c8e91-0ad7-24b0-6e59-0e6b6a114e74')



>>> st.complex_numbers()



complex_numbers()



>>> st.complex_numbers().example()



(-inf-infj)



>>> st.complex_numbers().example()



(nan+352724254975j)



>>> st.complex_numbers().example()



0j
```

We can build up complicated strategies from smaller ones, too. For example, the `lists` strategy takes another strategy as an argument, building lists of things generated by that argument.

```
>>> st.lists(st.integers()).example()



[297324786, 38]



>>> st.lists(st.integers()).example()



[13158, 3]



>>> st.lists(st.integers()).example()



[17, 27825, -25292, 30419, -8472, -30306, 6151414495842486117, 1264487630263387308, -10877, 1076876455, -10851]



>>> st.lists(st.booleans()).example()



[False, False, False, False, True, False, False, False, True, False]



>>> st.lists(st.booleans()).example()



[False, False, True, True]



>>> st.lists(st.booleans()).example()
```

Property-based testing in Kiro
------------------------------

As of today, Kiro will write property-based tests for you, both the property checking code and the generators, in order to test your requirements. Returning to our traffic light example from earlier, Kiro not only generates the property checking code we saw earlier, it adds the `@given` annotations on top of the method, listing the two Hypothesis strategies that we want to use.

```
@given(



timing_config=timing_config_strategy(),



operations=operation_sequence_strategy()



)



def test_safety_invariant_at_most_one_green(



timing_config: TimingConfig,



operations: list



):
```

Here is the strategy that Kiro wrote for our property. This code uses the Hypothesis strategy framework to build up a strategy over sequences of traffic light transitions. We can see the strategy referencing other strategies that Kiro has written, such as `signal_state_strategy`, allowing for code sharing between multiple property tests.

```
# Strategy for generating a sequence of operations



@st.composite



def operation_sequence_strategy(draw):



"""Generate a sequence of operations to perform on the control module."""



operations = []



num_operations = draw(st.integers(min_value=1, max_value=20))



for _ in range(num_operations):



op_type = draw(st.sampled_from(['transition', 'emergency_activate', 'emergency_deactivate']))



if op_type == 'transition':



direction = draw(direction_strategy)



state = draw(signal_state_strategy)



operations.append(('transition', direction, state))



elif op_type == 'emergency_activate':



direction = draw(direction_strategy)



operations.append(('emergency_activate', direction))



else:  # emergency_deactivate



operations.append(('emergency_deactivate',))



return operations
```

This test integrates out of the box with pytest, the standard Python testing framework. When `pytest` is executed, Hypothesis will generate 100 test cases, and make sure all of them pass the property.

It’s important for testing quality that input generation strategies indeed produce a variety of inputs. We can assess how well we are doing by examining those inputs, and the code covered when running them, using a tool called [Tyche](https://github.com/tyche-pbt/tyche-extension). Here are some samples of the inputs that the generator came up with, which Tyche shows us:

Loading image...![Tyche visualization showing sample generated test inputs with varying TimingConfig parameters and operation sequences](https://kiro.dev/images/blogs/property-based-testing/test.png?h=a077f5c4)

Here is a visualization Tyche produces to show code being executed by our property-based test. You can see that even after 50 trials, we’re still exploring new code paths.

Loading image...![chart showing % of Code Coverage line moving from above 50% toward 100%](https://kiro.dev/images/blogs/property-based-testing/coverage.png?h=08df3b1b)

A word of caution about code coverage: While it is an extremely common metric for measuring test suite effectiveness, is not the ultimate arbiter of test quality. Covering (i.e., executing) a line of code does not mean we’ve exhausted all the behavior on that line. Property testing can’t guarantee your program is absent of bugs, as it’s not an exhaustive technique. There could always be a counterexample that property-based testing fails to find. However, we believe that property-based testing is a more effective tool than traditional example-based testing at finding bugs, does a better job at tying your specifications and tests together, and takes the critical step of phrasing the program correctness problem in terms of concrete, executable specifications.

Counterexamples and shrinking
-----------------------------

Before we finish up this post, we want to talk about one final feature of property-based testing that is really helpful: *shrinking*. When a property test fails, you get an input that causes the property to fail, i.e. a counterexample. Ideally, you would like a *minimal* input, some small example that demonstrates the core of the problem that made the test fail. A giant counterexample likely contains extraneous data that has nothing to do with the problem, whereas a minimal example helps you (and likely the Kiro agent) identify the actual fault in the program, and repair it. Most property-based testing frameworks attempt to give you a minimal example through a process called “shrinking”. Let’s see how this works.

Imagine we’re implementing a set backed by a Search Tree. We would likely have the following property:

```
# Property: Given any two binary search trees, unioning them should result in a



# proper binary search tree.



@given(left = trees(), right = trees())



def test_union_maintains_invariant(left, right):



assert left.union(right).is_bst()
```

Running this test, we might get an output like:

```
Falsifying example:



left = Node(lhs=Empty(), rhs=Empty(), value=0)



right = Node(lhs=Empty(), rhs=Empty(), value=0)
```

But this wasn’t in fact the first falsifying example that Hypothesis found. Looking at Hypothesis logs, the first failing counterexample was actually the following:

```
Trying example: test_union(



lhs=Node(lhs=Empty(),



rhs=Node(lhs=Empty(),



rhs=Node(lhs=Empty(), rhs=Empty(), value=30),



value=-111),



value=-25482),



rhs=Node(lhs=Node(lhs=Empty(), rhs=Empty(), value=-26344),



rhs=Node(lhs=Empty(),



rhs=Node(lhs=Node(lhs=Empty(), rhs=Empty(), value=42),



rhs=Node(lhs=Node(lhs=Node(lhs=Empty(), rhs=Empty(), value=6076),



rhs=Empty(),



value=10768),



rhs=Empty(),



value=27223),



value=121),



value=-89),



value=-20602),



)
```

This would be a more annoying case to debug! **Shrinking systematically simplifies the failing input while checking it still triggers the failure.** In our example, Hypothesis removed unnecessary nodes, reduced integer values, and simplified the tree structure until it found the minimal case: two single-node trees both containing the value 0. This reveals the core issue—the union operation doesn't properly handle duplicate values—without the noise of a complex tree structure.

When Kiro generates property tests, it leverages the shrinking capabilities of the underlying PBT framework. This means that when a property test fails during development, you get an actionable, minimal counterexample that makes debugging significantly easier. The agent can use this minimal example to more easily understand the root cause and propose a fix, creating a tight feedback loop between specification, testing, and implementation. When Kiro finds that the implementation might be correct but it disagrees with the specification, or if the AI generated code looks fundamentally wrong in a non-trivial way, Kiro will surface this to the developer to make a choice: fix the code, fix the spec, or fix the PBT. Doing so combines human judgement with AI and PBTs to more clearly align the implementation to developer intent.

Conclusion
----------

Kiro’s inclusion of property-based testing is a shift in how we think about correctness with AI coding tasks, moving from checking individual examples to validating universal properties across entire input spaces. By automatically translating natural language specifications into executable properties and generating comprehensive test cases, Kiro creates a powerful feedback loop that helps both AI agents and human developers build more reliable software. This approach not only finds bugs that traditional testing misses, but also maintains a clear, traceable link between requirements and the tests that validate them. While PBT cannot guarantee the absence of all bugs, it provides significantly stronger evidence of correctness than example-based testing alone, making it an essential tool for specification-driven development.

For more information on LLMs and property-based testing please see the following research papers:

* [QuickCheck](https://dl.acm.org/doi/10.1145/351240.351266)
* [Can LLMs write good PBTs](https://arxiv.org/abs/2307.04346)
* [Agentic PBT](https://arxiv.org/abs/2510.09907)
* [Use Property-Based Testing to Bridge LLM Code Generation and Validation](https://arxiv.org/abs/2506.18315)
* [Tyche](https://harrisongoldste.in/papers/uist24-tyche.pdf) [PDF]

[Download Kiro](/downloads/), and try [property-based testing](/docs/specs/correctness/) with [specs](/docs/specs/).
