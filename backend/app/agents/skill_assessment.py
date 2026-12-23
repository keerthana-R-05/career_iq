"""Role and tier-specific assessment bank. Written responses are not auto-scored."""
ROLE_BANKS = {
'python developer': {
'interview': [
('List vs tuple vs set vs dict','Explain mutability, ordering, uniqueness and lookup trade-offs.','Mutability, ordering, uniqueness, average lookup complexity.'),
('is vs ==','Explain object identity versus value equality.','Identity versus equality; avoid relying on interning.'),
('Mutable default arguments','Why is def f(x=[]) risky, and how do you fix it?','Default evaluated once; use None and initialise inside.'),
('Shallow vs deep copy','Explain shared nested references and copy.copy vs copy.deepcopy.','Nested references, shallow copy, recursive deep copy.'),
('*args and **kwargs','Explain variable positional and keyword arguments.','Positional tuple, keyword dictionary, forwarding.'),
('List comprehensions vs generators','Compare readability, evaluation and memory use.','Eager list versus lazy generator and memory efficiency.'),
('Exception handling','Explain try, except, else and finally.','Narrow exception handling, cleanup, avoid bare except.'),
('OOP basics','Explain __init__, self, inheritance and class attributes.','Instance, constructor, inheritance, class vs instance attributes.'),
('Modules, packages and virtual environments','Why do Python projects use packages and virtual environments?','Imports, dependency isolation, reproducible environments.'),
('Python and SQL','How should Python interact safely with a SQL database?','Parameterized queries, SQL injection prevention, INNER vs LEFT JOIN.')],
'coding': ('Two Sum','Given a list of integers and a target, return the indices of two numbers that add to the target in O(n) time using a dictionary.','Use a dictionary of previously seen values and indices; handle no solution clearly.'),
'debug': ('Duplicate removal bug','Find and fix the bug in code that removes duplicates while iterating: for x in nums: if nums.count(x) > 1: nums.remove(x).','Explain that mutating a list during iteration can skip elements; build a new list or use a seen set.')},
'java developer': {
'interview': [
('== vs .equals() and hashCode()','Explain reference equality, value equality and the hashCode contract.','Reference vs value; equal objects must have equal hash codes.'),
('OOP pillars','Compare abstract classes and interfaces.','Encapsulation, inheritance, polymorphism, abstraction; state and default methods.'),
('Primitives vs wrappers','Explain autoboxing and possible null-unboxing errors.','Primitive values vs wrapper objects; NullPointerException risk.'),
('ArrayList, LinkedList and HashMap','Compare their underlying structures and typical use cases.','Dynamic array, linked nodes, hashing and collisions.'),
('Checked vs unchecked exceptions','Explain the difference and try-with-resources.','Compile-time handling vs runtime exceptions; resource closure.'),
('final, finally and finalize','Explain how these three differ.','final modifier; finally block; finalize deprecated and not reliable.'),
('Access modifiers','Explain private, default, protected and public.','Visibility within class, package, subclass and everywhere.'),
('Overloading vs overriding','Explain compile-time and runtime polymorphism.','Different parameter lists vs inherited method implementation.'),
('String immutability and StringBuilder','Why use StringBuilder for repeated concatenation?','Immutable strings; avoid repeated intermediate objects.'),
('Thread vs process','Compare a process, thread and Runnable.','Address-space isolation vs shared process memory; task execution.')],
'coding': ('Balanced brackets','Check whether a string containing (), {} and [] is balanced using a stack.','Push opening brackets; match and pop closing brackets; stack must end empty.'),
'debug': ('String and Integer comparison bug','Fix a String comparison / NullPointerException or Integer comparison bug using equals or Objects.equals.','Use value equality; null-safe comparison; do not use == for wrapper values.')},
'frontend developer': {
'interview': [
('CSS box model','Explain content, padding, border and margin, including border-box.','Correct box model and box-sizing.'),
('Flexbox vs Grid','When would you use Flexbox and when Grid?','One-dimensional vs two-dimensional layout.'),
('var, let and const','Explain scope, hoisting and temporal dead zone.','Function/block scope and declaration behaviour.'),
('== vs ===','Explain type coercion and strict comparison.','Equality with and without coercion.'),
('Event bubbling and delegation','Explain event propagation and delegation.','Bubbling and parent-level listener.'),
('Semantic HTML and accessibility','Why use buttons, labels, alt text and keyboard focus?','Semantics, accessible names and keyboard navigation.'),
('Promises and async/await','Explain resolve, reject and error handling.','Asynchronous flow and try/catch.'),
('React props vs state','How do props and state differ?','Immutable parent inputs vs component state and re-render.'),
('React list keys','Why are stable keys important when rendering lists?','Stable identity and reconciliation.'),
('HTTP and CORS','Explain common status codes and why CORS exists.','HTTP response classes and browser cross-origin policy.')],
'coding': ('Flatten nested array','Flatten a nested array by one level (or recursively) without mutating the original.','Correct traversal/flat usage and no mutation.'),
'debug': ('React stale state','Fix a counter that calls setCount(count + 1) three times but increases only once.','Use functional updates: setCount(c => c + 1).')},
'data analyst': {
'interview': [
('SQL joins','Compare INNER, LEFT, RIGHT and FULL JOIN and their NULL behaviour.','Which rows are retained and where NULLs appear.'),
('WHERE vs HAVING','Explain when each clause filters data.','Rows before grouping vs aggregated groups.'),
('Mean vs median','When is median more useful than mean?','Outliers and skewed distributions.'),
('Correlation vs causation','Why does correlation not prove causation?','Confounders and spurious relationships.'),
('NULL handling','How do SQL and Pandas handle missing values?','COUNT(col) vs COUNT(*), aggregate NULL behaviour.'),
('Primary vs foreign key','Explain their roles in relational databases.','Uniqueness and referential integrity.'),
('Pivot tables and lookups','Explain pivot tables and XLOOKUP/VLOOKUP.','Summarisation, lookup keys and exact matching.'),
('Data cleaning','Describe a practical data-cleaning checklist.','Duplicates, missing values, formats and impossible values.'),
('Chart selection','When would you use bar, line and scatter charts?','Match visualisation to categories, trends and relationships.'),
('Report validation','How do you validate a report before sharing it?','Reconcile totals and row counts to source data.')],
'coding': ('Top 3 customers by completed spend','Given orders(order_id, customer_id, amount, status), write SQL to return the top 3 customers by total completed spend.','Filter completed orders, group by customer, sum amount, order descending, limit 3.'),
'debug': ('Duplicate revenue / currency parsing','Fix inflated SUM(amount) after a one-to-many join, or fix a Pandas groupby mean when currency values are strings such as "$1,200".','Pre-aggregate before joining / deduplicate grain; clean currency strings and convert to numeric.')},
'qa automation engineer': {
'interview': [
('Manual vs automation testing','When is manual testing preferable and when is automation useful?','Repeatable regression vs exploratory and UX judgement.'),
('Severity vs priority','Explain the difference with examples.','Technical impact vs business urgency.'),
('Bug report essentials','What should a good defect report contain?','Reproduction steps, expected/actual, environment and evidence.'),
('Test Pyramid','Explain the test pyramid.','Many unit/API tests, fewer UI end-to-end tests.'),
('Smoke, sanity and regression','Differentiate these testing types.','Build health, focused change check and broad regression.'),
('Test locators','Compare id, data-testid, role and XPath.','Prefer stable semantic/test attributes.'),
('Wait strategies','Compare implicit and explicit waits.','Synchronisation and avoiding fixed sleeps.'),
('HTTP status codes','Which status codes matter in API testing?','200/201, 400, 401/403, 404, 409 and 500.'),
('Positive and negative testing','Give examples of positive, negative and boundary tests.','Happy path, invalid inputs, boundaries and access control.'),
('Version control for QA','How should QA engineers use Git and pull requests?','Branches, reviews and avoiding secrets/test data in Git.')],
'coding': ('Validate active users in JSON','Write a function or test assertion verifying every active user has a non-empty email and a unique id.','Filter active users; validate email; check uniqueness of IDs.'),
'debug': ('Flaky login/checkout test','Fix a test that checks the dashboard immediately after click or reuses a hardcoded email causing 409 Conflict.','Wait for expected UI/network state; generate unique test data and clean up.')}
}

ROLE_ALIASES = {'python developer':'python developer','java developer':'java developer','frontend developer':'frontend developer','data analyst':'data analyst','qa automation engineer':'qa automation engineer'}

def _key(role):
    low=(role or '').lower()
    return next((k for k in ROLE_BANKS if k in low), 'python developer')

def questions_for(role: str, tier: str='fresher'):
    bank=ROLE_BANKS[_key(role)]
    result=[]
    for i,(title,prompt,expect) in enumerate(bank['interview'],1):
        result.append({'id':f'interview_{i}','skill':title,'type':'interview','question':f'{title}: {prompt}'})
    for typ in ('coding','debug'):
        title,prompt,expect=bank[typ]
        result.append({'id':typ,'skill':title,'type':typ,'question':f'{title}: {prompt}'})
    return result

def score_answers(role: str, answers: dict):
    bank=ROLE_BANKS[_key(role)]
    required=12
    completed=sum(1 for i in range(1,11) if str(answers.get(f'interview_{i}','')).strip())
    completed+=sum(1 for k in ('coding','debug') if str(answers.get(k,'')).strip())
    return {'score':None,'correct':None,'total':required,'answered':completed,'completion_percent':round(completed/required*100),
            'evaluation_status':'submitted_for_review','note':'Written interview, coding and debugging responses are saved. This prototype does not automatically grade free-text responses; a rubric or evaluator is required for a proficiency score.'}
