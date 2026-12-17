# Contributing to PG Algorithm Lab

Thank you for your interest in contributing to PG Algorithm Lab!

PG Algorithm Lab is an open-source exploration of algorithms,
mathematics, computer science, and computational thinking
through history, theory, implementation, and experimentation.

Whether you are a student, software engineer, mathematician,
researcher, or simply someone curious about how things work,
your contributions are welcome.

Every improvement, however small, helps make this repository
a better learning resource.

> Stay curious. Think deeply. Build openly.

---

## Table of Contents

- [Project Philosophy](#project-philosophy)
- [Ways to Contribute](#ways-to-contribute)
- [Getting Started](#getting-started)
- [Repository Structure](#repository-structure)
- [Naming Conventions](#naming-conventions)
- [Adding a New Algorithm](#adding-a-new-algorithm)
- [Documentation Standards](#documentation-standards)
- [Coding Standards](#coding-standards)
- [Mathematical Standards](#mathematical-standards)
- [Testing Guidelines](#testing-guidelines)
- [Performance Benchmarking](#performance-benchmarking)
- [Visualization Guidelines](#visualization-guidelines)
- [Commit Message Guidelines](#commit-message-guidelines)
- [Branch Naming Conventions](#branch-naming-conventions)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Reporting Issues](#reporting-issues)
- [AI-Assisted Contributions](#ai-assisted-contributions)
- [Academic Integrity](#academic-integrity)
- [Community Guidelines](#community-guidelines)
- [License](#license)

---

## Project Philosophy

PG Algorithm Lab is built around five fundamental pillars.

| Pillar | Purpose |
|--------|---------|
| History | Understand where computational ideas originated |
| Mathematics | Understand why algorithms work |
| Engineering | Implement correct and maintainable solutions |
| Application | Explore practical and real-world problems |
| Experimentation | Discover insights through computational experiments |

Contributions should support one or more of these pillars.

We value:

- Correctness
- Clarity
- Simplicity
- Readability
- Reproducibility
- Educational value
- Intellectual curiosity
- Continuous improvement

Readable code and clear explanations are especially important
in an educational repository.

---

## Ways to Contribute

There are many ways to contribute, regardless of your
technical experience.

### Beginners

- Fix spelling and grammatical errors.
- Improve formatting.
- Correct broken links.
- Add simple examples.
- Improve existing explanations.
- Suggest interesting algorithms.
- Add relevant references.

### Intermediate Contributors

- Implement new algorithms.
- Add alternative implementations.
- Write automated unit tests.
- Improve mathematical explanations.
- Identify and fix bugs.
- Add practical applications.
- Improve existing documentation.

### Advanced Contributors

- Develop mathematical proofs.
- Improve computational efficiency.
- Implement advanced algorithms.
- Create performance benchmarks.
- Develop interactive visualizations.
- Design computational experiments.
- Improve repository automation.
- Review algorithm correctness.

---

## Getting Started

### 1. Prerequisites

Install the tools relevant to your contribution.

| Tool | Purpose |
|------|---------|
| Git | Version control |
| Python 3 | Python implementations |
| Node.js | JavaScript implementations and tests |
| VS Code | Recommended code editor |
| Web browser | Interactive visualizations |

Documentation-only contributions do not require a programming
language runtime.

### 2. Fork the Repository

Create a fork of PG Algorithm Lab using the Fork button
on GitHub.

### 3. Clone Your Fork

Replace YOUR_USERNAME with your GitHub username.

```bash
git clone https://github.com/YOUR_USERNAME/pg-algorithm-lab.git
```

```bash
cd pg-algorithm-lab
```

### 4. Configure the Upstream Repository

Replace ORIGINAL_OWNER with the original repository owner's
GitHub username.

```bash
git remote add upstream https://github.com/ORIGINAL_OWNER/pg-algorithm-lab.git
```

Verify your remote configuration.

```bash
git remote -v
```

### 5. Create a New Branch

```bash
git switch -c feat/prime-number-check
```

### 6. Make Your Changes

Implement your changes and verify that they work correctly.

### 7. Commit Your Changes

```bash
git status
git add .
git diff --staged
git commit -m "feat: implement prime number check"
```

Review staged files carefully before committing.

### 8. Push Your Branch

```bash
git push -u origin feat/prime-number-check
```

### 9. Submit a Pull Request

Open your fork on GitHub and create a pull request targeting
the main branch of the original repository.

---

## Repository Structure

The repository follows a category-based directory structure.

Example:

    pg-algorithm-lab/
    ├── README.md
    ├── LICENSE
    ├── CONTRIBUTING.md
    ├── ROADMAP.md
    ├── templates/
    │   └── algorithm-template.md
    │
    ├── 01-mathematics/
    │   ├── 001-euclidean-algorithm/
    │   │   ├── README.md
    │   │   ├── euclidean_algorithm.py
    │   │   ├── euclidean_algorithm.js
    │   │   ├── test_euclidean_algorithm.py
    │   │   └── test_euclidean_algorithm.js
    │   │
    │   └── 002-prime-number-check/
    │       ├── README.md
    │       ├── prime_number_check.py
    │       └── test_prime_number_check.py
    │
    ├── 02-searching/
    ├── 03-sorting/
    ├── 04-data-structures/
    └── 05-graph-theory/

Some directories and files represent planned additions.

### Algorithm Directory Structure

Each algorithm should have its own directory.

| File | Requirement |
|------|-------------|
| README.md | Required |
| At least one implementation | Required |
| Corresponding unit tests | Required |
| Additional language implementation | Optional |
| Benchmark script | Optional |
| Interactive visualization | Optional |
| Experiment documentation | Optional |
| Supporting assets | Optional |

---

## Naming Conventions

Consistent naming makes the repository easier to navigate,
maintain, and automate.

### Directory Naming

Use lowercase letters and hyphens.

Category format:

```text
NN-category-name
```

Examples:

```text
01-mathematics
02-searching
03-sorting
```

Algorithm format:

```text
NNN-algorithm-name
```

Examples:

```text
001-euclidean-algorithm
002-prime-number-check
003-fibonacci-sequence
```

Algorithm IDs are unique across the repository.

Before adding a new algorithm, check the main algorithm index
and coordinate the proposed ID with the maintainer to avoid
numbering conflicts.

### File Naming

Use lowercase snake_case for source files.

| File Type | Example |
|-----------|---------|
| Python | euclidean_algorithm.py |
| JavaScript | euclidean_algorithm.js |
| Python Test | test_euclidean_algorithm.py |
| JavaScript Test | test_euclidean_algorithm.js |
| Benchmark | benchmark.py |
| Visualization | visualization.html |
| Documentation | README.md |

### Function Naming

| Language | Convention | Example |
|----------|------------|---------|
| Python | snake_case | gcd_iterative() |
| JavaScript | camelCase | gcdIterative() |

### Variable Naming

Use meaningful and descriptive variable names.

Good:

```python
remainder = a % b
```

Avoid unnecessary ambiguity:

```python
temp_value_1 = a % b
```

Short mathematical variable names such as a, b, n, i, and j
are acceptable when their meaning is clear.

---

## Adding a New Algorithm

Before contributing a new algorithm:

1. Check whether the algorithm already exists.
2. Review the repository roadmap.
3. Identify the appropriate category.
4. Open an issue to propose the algorithm.
5. Coordinate the algorithm ID with the maintainer.

Small corrections and improvements can be submitted directly.

### Step 1 — Create the Algorithm Directory

Example:

```text
01-mathematics/002-prime-number-check/
```

### Step 2 — Create the Documentation

Copy the documentation template:

[Algorithm Documentation Template](./templates/algorithm-template.md)

Rename the copied file to README.md.

Replace all template placeholders and remove sections
that do not apply.

### Step 3 — Implement the Algorithm

Provide at least one working implementation.

Python and JavaScript are the primary languages of this
repository.

Additional programming languages may be proposed through
GitHub Issues.

### Step 4 — Add Unit Tests

Verify normal inputs, boundary conditions, and relevant
edge cases.

### Step 5 — Update the Algorithm Index

Add the algorithm to the main README.md with its:

- Algorithm ID
- Algorithm name
- Relative directory link
- Difficulty level
- Time complexity
- Completion status

### Step 6 — Verify Your Contribution

Run the implementation and all relevant tests before
submitting your pull request.

---

## Documentation Standards

Documentation is an essential part of every algorithm.

Write documentation in English using clear and accessible
language.

### Essential Sections

Every new algorithm should include the following content.

| Section | Purpose |
|---------|---------|
| Introduction | Explain the algorithm |
| Overview | Summarize technical characteristics |
| Problem Statement | Define the problem, inputs, and outputs |
| Intuition | Explain the fundamental idea |
| How It Works | Demonstrate step-by-step execution |
| Pseudocode | Provide a language-independent explanation |
| Implementation | Link to working source code |
| Correctness and Complexity | Explain correctness and efficiency |
| Testing | Document test cases and edge cases |
| Applications | Provide practical examples |
| References | Credit relevant sources |

### Recommended Sections

- Historical background
- Mathematical foundation
- Algorithm visualization
- Advantages and limitations
- Common implementation mistakes
- Alternative approaches
- Interesting facts
- Coding challenges
- Related algorithms

### Optional Sections

- Formal mathematical proofs
- Interactive demonstrations
- Performance benchmarks
- Computational experiments
- Research extensions

### Documentation Principles

- Explain concepts before presenting complex code.
- Define unfamiliar mathematical terminology.
- Use consistent Markdown formatting.
- Include realistic and reproducible examples.
- Use relative links for repository files.
- Remove unused template placeholders.
- Verify that examples match the source code.
- Avoid unnecessary repetition.
- Keep explanations accessible to learners.

Source files are the authoritative implementations.

Code excerpts included in documentation should remain
consistent with those files.

---

## Coding Standards

### General Principles

- Prioritize correctness and readability.
- Keep functions focused on a single responsibility.
- Use descriptive function and variable names.
- Avoid unnecessary dependencies.
- Separate algorithm logic from user interaction.
- Document assumptions and limitations.
- Handle relevant edge cases.
- Avoid hardcoded solutions.
- Prefer standard library functionality when appropriate.

When implementing an algorithm for educational purposes,
implement the core logic directly.

Built-in implementations may be used for verification,
comparison, and benchmarking.

### Python Guidelines

- Follow PEP 8 conventions.
- Use four spaces for indentation.
- Use snake_case for functions and variables.
- Include type annotations where practical.
- Include docstrings for public functions.
- Use a main entry-point guard for demonstrations.
- Prefer the Python standard library.

Example:

```python
def gcd_iterative(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor of two integers.
    """

    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


if __name__ == "__main__":
    print(gcd_iterative(48, 18))
```

### JavaScript Guidelines

- Use modern JavaScript syntax.
- Use camelCase for functions and variables.
- Prefer const for values that are not reassigned.
- Use let when reassignment is necessary.
- Use strict equality comparisons.
- Document public functions with JSDoc.
- Avoid unnecessary global variables.
- Separate demonstrations from reusable logic.

Example:

```javascript
/**
 * Calculate the greatest common divisor.
 *
 * @param {number} a - First safe integer.
 * @param {number} b - Second safe integer.
 * @returns {number} Greatest common divisor.
 */
function gcdIterative(a, b) {
    a = Math.abs(a);
    b = Math.abs(b);

    while (b !== 0) {
        [a, b] = [b, a % b];
    }

    return a;
}
```

### Comments

Comments should explain important decisions, mathematical
relationships, and non-obvious behavior.

Avoid comments that simply repeat the code.

---

## Mathematical Standards

Mathematical accuracy is a core principle of PG Algorithm Lab.

### General Guidelines

- Define mathematical variables.
- State relevant assumptions.
- Explain the reasoning behind formulas.
- Use consistent mathematical notation.
- Verify numerical examples.
- Distinguish mathematical definitions from programming conventions.
- Cite relevant mathematical references.

### Mathematical Expressions

Use LaTeX-compatible mathematical expressions in Markdown.

Example:

$$
\gcd(a,b)=\gcd(b,a\bmod b)
$$

### Complexity Analysis

Include time complexity and auxiliary space complexity.

Where applicable, explain:

- Best-case complexity
- Average-case complexity
- Worst-case complexity
- Amortized complexity
- Recursion stack usage
- Output storage requirements

Define the input size and computational model used in
the analysis.

Avoid claiming an average-case complexity without specifying
the relevant assumptions.

### Proof of Correctness

Choose an appropriate proof technique when useful.

Examples include:

- Direct proof
- Mathematical induction
- Loop invariants
- Structural induction
- Proof by contradiction
- Exchange arguments
- Probabilistic analysis

Simple algorithms may use a concise correctness explanation.

---

## Testing Guidelines

Every new algorithm implementation should include automated
tests appropriate to its behavior.

### Recommended Test Coverage

| Test Type | Purpose |
|-----------|---------|
| Standard cases | Verify typical inputs |
| Boundary cases | Verify behavior near limits |
| Edge cases | Check unusual valid inputs |
| Invalid inputs | Verify documented validation behavior |
| Regression tests | Prevent previously fixed defects |
| Property-based tests | Verify mathematical properties |
| Differential tests | Compare with trusted implementations |

### Python Testing

Use the built-in unittest framework by default.

Example:

```python
import unittest
import math

from euclidean_algorithm import gcd_iterative


class TestEuclideanAlgorithm(unittest.TestCase):

    def test_standard_case(self):
        self.assertEqual(gcd_iterative(48, 18), 6)

    def test_zero_input(self):
        self.assertEqual(gcd_iterative(0, 15), 15)

    def test_negative_input(self):
        self.assertEqual(gcd_iterative(-48, 18), 6)

    def test_reference_implementation(self):
        self.assertEqual(
            gcd_iterative(100, 75),
            math.gcd(100, 75)
        )


if __name__ == "__main__":
    unittest.main()
```

Run tests from the corresponding algorithm directory.

```bash
python -m unittest -v test_euclidean_algorithm.py
```

### JavaScript Testing

Use the built-in Node.js test runner when possible.

Example command:

```bash
node --test test_euclidean_algorithm.js
```

### Testing Principles

- Keep tests independent.
- Use descriptive test names.
- Verify expected results.
- Test all contributed implementation variants.
- Make randomized tests reproducible.
- Include regression tests when fixing bugs.
- Avoid dependencies on external services.

---

## Performance Benchmarking

Performance benchmarks are encouraged for algorithms with
multiple implementations or interesting performance
characteristics.

### Benchmark Requirements

Document the following information:

- Hardware specifications
- Operating system
- Programming language version
- Input sizes
- Input generation method
- Number of repetitions
- Timing methodology
- Measurement units

### Benchmark Principles

- Report actual measured results.
- Use comparable input conditions.
- Verify correctness before measuring performance.
- Avoid including unrelated operations in execution time.
- Account for runtime warm-up where relevant.
- Report variation across repeated measurements.
- Explain unexpected results honestly.

Clearly distinguish theoretical computational complexity
from measured execution performance.

---

## Visualization Guidelines

Visualizations are encouraged when they improve understanding
of algorithm behavior.

### Recommended Technologies

- Mermaid
- HTML
- CSS
- JavaScript
- SVG
- Canvas

### Visualization Principles

- Keep visualizations accurate.
- Clearly label inputs, operations, and outputs.
- Provide step-by-step execution where practical.
- Include reset and replay controls when appropriate.
- Consider keyboard accessibility.
- Avoid relying exclusively on color to communicate meaning.
- Prefer lightweight browser-based implementations.
- Avoid unnecessary external dependencies.

Interactive visualizations should work independently
whenever practical.

---

## Commit Message Guidelines

PG Algorithm Lab follows a simplified Conventional Commits
format.

### Format

```text
type: short description
```

An optional scope may be included.

```text
type(scope): short description
```

### Commit Types

| Type | Purpose |
|------|---------|
| feat | Add a new algorithm or feature |
| fix | Correct a bug |
| docs | Improve documentation |
| test | Add or improve tests |
| refactor | Improve code structure without changing behavior |
| perf | Improve performance |
| style | Apply code formatting changes |
| chore | Perform maintenance tasks |
| ci | Update continuous integration |
| build | Update build configuration or dependencies |

### Examples

```text
feat: implement Euclidean algorithm
```

```text
feat(math): add prime number checker
```

```text
fix: handle zero inputs in subtraction-based GCD
```

```text
docs: explain mathematical foundation of binary search
```

```text
test: add edge cases for Fibonacci sequence
```

```text
perf: improve memory efficiency of merge sort
```

```text
refactor: separate algorithm logic from visualization
```

### Commit Principles

- Use concise and descriptive messages.
- Use the imperative mood.
- Keep each commit focused on a meaningful change.
- Avoid unrelated changes in the same commit.
- Explain important decisions in the commit body when needed.

Avoid vague commit messages such as:

```text
update
fix stuff
changes
new code
final version
```

---

## Branch Naming Conventions

Use descriptive lowercase branch names.

| Branch Type | Example |
|-------------|---------|
| Feature | feat/prime-number-check |
| Bug Fix | fix/gcd-zero-input |
| Documentation | docs/euclidean-history |
| Testing | test/gcd-edge-cases |
| Refactoring | refactor/fibonacci |
| Performance | perf/merge-sort |
| Maintenance | chore/update-templates |

Keep each branch focused on one contribution.

---

## Pull Request Guidelines

A pull request should clearly explain what changed and why.

### Suggested Pull Request Template

```markdown
## Summary

Briefly describe the contribution.

## Type of Change

- [ ] New algorithm
- [ ] Bug fix
- [ ] Documentation improvement
- [ ] Unit tests
- [ ] Performance improvement
- [ ] Visualization
- [ ] Refactoring
- [ ] Experiment
- [ ] Other

## Related Issue

Reference the relevant issue, if applicable.

## Implementation Details

Explain the approach and important design decisions.

## Complexity Analysis

Time complexity:

Auxiliary space complexity:

## Testing

Describe how the changes were verified.

## Additional Notes

Include relevant assumptions, limitations, or references.
```

### Submission Checklist

Complete all applicable items before submitting.

- [ ] The implementation works correctly.
- [ ] The code follows repository naming conventions.
- [ ] Relevant tests have been added or updated.
- [ ] All relevant tests pass.
- [ ] Edge cases have been considered.
- [ ] Mathematical explanations have been verified.
- [ ] Complexity analysis has been reviewed.
- [ ] Documentation has been updated.
- [ ] Examples match the implementation.
- [ ] The algorithm index has been updated when necessary.
- [ ] Relative links work correctly.
- [ ] No unused template placeholders remain.
- [ ] No credentials or confidential information are included.
- [ ] Relevant sources have been credited.

### Review Process

Contributions will be reviewed for:

1. Correctness
2. Educational value
3. Readability
4. Mathematical accuracy
5. Test coverage
6. Documentation quality
7. Consistency with the project

The maintainer may request changes before merging.

---

## Reporting Issues

GitHub Issues can be used to report problems or suggest
improvements.

### Bug Reports

Include the following information:

- Algorithm name
- Programming language
- Runtime version
- Description of the problem
- Steps to reproduce
- Input values
- Expected result
- Actual result
- Relevant error messages

### Algorithm Suggestions

Include:

- Proposed algorithm name
- Category
- Problem being solved
- Educational value
- Practical applications
- Relevant references
- Suggested implementation approach

### Documentation Improvements

Suggestions may include:

- Incorrect mathematical statements
- Missing explanations
- Historical inaccuracies
- Broken links
- Incorrect examples
- Formatting issues
- Typographical errors

---

## AI-Assisted Contributions

AI-assisted contributions are welcome.

AI tools may be used to support:

- Brainstorming
- Algorithm exploration
- Code generation
- Refactoring
- Documentation drafting
- Test case generation
- Mathematical explanations
- Visualization development
- Translation

Contributors remain responsible for the quality and
correctness of their submissions.

Before submitting AI-assisted work:

- Understand the submitted implementation.
- Review generated code carefully.
- Run relevant tests.
- Verify mathematical claims.
- Check references and historical facts.
- Remove fabricated citations.
- Verify licensing compatibility.
- Avoid including confidential or personal information.

Please mention substantial AI assistance in the pull request
description when it materially contributed to the implementation
or explanation.

AI is a useful learning and engineering tool.
Human judgment remains essential.

---

## Academic Integrity

PG Algorithm Lab encourages learning, experimentation,
and independent implementation.

Contributors should:

- Credit original authors where appropriate.
- Cite research papers, books, and external resources.
- Respect applicable software licenses.
- Avoid copying solutions without appropriate attribution
  and permission.
- Clearly identify adapted implementations.
- Distinguish original experiments from referenced results.
- Avoid fabricated research findings or benchmark results.

Use synthetic, anonymized, or publicly available datasets
with appropriate permissions for practical examples.

Never include confidential organizational data, private
employee records, credentials, or proprietary source code.

---

## Community Guidelines

PG Algorithm Lab aims to provide a welcoming environment
for continuous learning.

Please:

- Respect contributors of all experience levels.
- Provide constructive feedback.
- Explain technical disagreements clearly.
- Be open to corrections.
- Encourage questions.
- Focus discussions on ideas and implementations.
- Share knowledge generously.

Mistakes are part of learning.

Thoughtful corrections are valuable contributions.

---

## License

By submitting a contribution, you agree that your contribution
may be distributed under the MIT License used by this repository.

Only contribute material that you have the right to share
under these terms.

See the [LICENSE](./LICENSE) file for details.

---

## Thank You

Every algorithm, explanation, correction, and experiment
contributes to a growing collection of shared knowledge.

Thank you for helping make computer science more accessible,
understandable, and enjoyable.

---

[Back to PG Algorithm Lab](./README.md)

**Part of the PG Labs open-source collection.**

*Stay curious. Think deeply. Build openly.*

Maintained by **PG**.
