# Create new definitions agent

## General Definition Guidelines

Put alternative names and abbreviations in `aliases`. Do not repeat them in the content just to introduce another name (e.g. "also called X" or "sometimes known as Y"). Use an alias in an explanation or example when it adds meaning.

Inside file `src\definit_db\data_md\index.md` all currently created definitions can be found.

Inside directory `src\definit_db\data` we place all definitions in the form of python modules. Each module should be named after the definition it contains, and the definition itself should be a class with the same name as the module. Each module should contain only one definition. Each module is placed in a subdirectory named after the category of the definition. For example, if we have a definition of a "User", it should be placed in a module named `user.py` inside a subdirectory named `entities`. The class inside `user.py` should be named `User`. This structure helps to keep the definitions organized and easy to find.

## Create a new definition steps

0. Check if a new definition does not exist already. All the existing definitions can be found here: `src\definit_db\data_md\index.md`.
1. Determine the category of the definition (e.g., mathematics\foundamental, computer_science\algorithms\searching, etc.).
2. Create a new subdirectory inside `src\definit_db\data` with the name of the category if it does not already exist.
3. Create a new python module inside the category subdirectory with the name of the definition (e.g., `user.py` for a "User" definition).
4. Inside the module, define a definition class with the same name as the module (e.g., `User` class inside `user.py`).
5. Figure out dependencies of the definition and import them if necessary.
6. If any dependency is not created yet, you should create it first before creating the new definition. This will ensure that all dependencies are properly defined and can be used in the new definition without any issues. If any of the dependencies of dependency does not exist - please create it as well.
7. You should replace all used definitions in the new definition with their corresponding classes. For example, if the "User" definition has a dependency on a "Profile" definition, you should import the "Profile" class and use it in the "User" class instead of just mentioning "Profile". Every reference is such an import, whatever the field of the referenced definition: a definition may reference definitions of any field, and it never builds the `DefinitionKey` of another definition itself.
   Every wording counts: a plural, a capitalised form, a verb form of the same concept (`[sorted](mathematics/sorting)`, `[computes](mathematics/computation)`) or an alias. The phrases that refer to a definition are its name, its aliases and the `forms` declared in its module (`forms = ("sorted", "sorts")`, right below the class line); when the new definition uses such a wording that is not declared yet, add it to the `forms` of the referenced definition. A word that is an inflection of the word of a definition is a form of it whatever it means there (a plural, a verb form, a negation: `scaling` for `scale`, `based` for the alias `base` of the radix, `unsorted` for `sorting`), so it is never an everyday word (the checker names the definition when a new word, an everyday word or the plural of a longer name or alias looks like such a form: declare it there); a word that is only derived from the word of a definition and is another word (`perform` for `performance`, `point` for `pointer`) is an everyday word and is declared as a form only when it names the concept (`isomorphic` for `isomorphism`). A wording that means something else in the new definition (the verb "sets" for the definition `set`, "the process of" for `process`) stays plain text and is declared in the new module: `plain_mentions = ("sets", "process")` below `forms`. Every word of the content that is not a phrase of a definition has to be an everyday word: the everyday words are listed in `src/definit_db/data/everyday_words.py` (alphabetical order, lowercase, one word per line). The checker reports a word that is in neither list: add it to that file when it is an ordinary word, and create a definition for it and reference it when it is a specialized word. A reference may use an everyday word as a shorthand (`[time](mathematics/time_complexity)`), and nothing searches for everyday words.
8. Add the new definition to the index `src\definit_db\data\field\index.py`: import its constant there and add it to `DEFINITIONS` at its place between the most basic and the most advanced definition. This is the only index; a definition of the `artificial_intelligence` category goes into `src\definit_db\data\field\computer_science\definitions\artificial_intelligence\index.py` instead, which the index includes. A definition module never imports the index.
9. Run all tests inside `test` directory to ensure that the new definition does not break any existing functionality and that it works as expected. This is an important step to maintain the integrity of the codebase and to catch any potential issues early on. `test/test_reference_guardrail.py` fails when the new definition mentions a definition without referencing it, uses a wording in a reference that the referenced definition does not declare, uses a word that is neither a phrase of a definition nor an everyday word, or declares a plain mention that it does not use.
10. Review the create definitions. Check if all references are used and if they make sense.
11. Run ruff check and fix the issues if there are any: `uv run ruff check --fix .`. Run the import contract as well: `cd src && uv run lint-imports --config ../.importlinter`.
12. Run the reference check: `cd src && uv run python -m definit_db.find_missing_references`. Its report must be empty. For every reported mention: add the reference when it is the same concept; declare the wording in `plain_mentions` of the new module when it means something else there; when the reference would create a cycle, redefine one of the definitions so that the reference can be added instead of leaving the mention as plain text.

## Instruction execution

Please now create new definitions following the above steps.

The new definitions are:
- "1D Dynamic Programming"
- "Multidimensional Dynamic Programming"
