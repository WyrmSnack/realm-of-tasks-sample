# Test Failure Report

**Date:** February 7, 2026  
**Scope:** Multi-Agent-System-Generated-Software-Engineering workspace

---

## Executive Summary

| Test Suite | Status | Passed | Failed | Error |
|------------|--------|--------|--------|-------|
| **iso-cli** | All pass | 176 | 0 | — |
| **iso-core** | Collection error | — | — | ImportError (crewai) |
| **iso-dev** | Partial | 49 | 2 | workflow run 400 |
| **taskmanagerRPG** | Collection error | — | — | SQLAlchemy table conflict |

---

## 1. iso-core: Import Error (Cannot Run Tests)

### Failure
```
ImportError while loading conftest
'...\Isorythm\iso-core\tests\conftest.py'
...
iso_core\tools\code_analysis_tool.py:12: in <module>
    from crewai.tools import BaseTool
E   ModuleNotFoundError: No module named 'crewai'
```

### Root Cause
`conftest.py` imports `iso_core.api.main.app`, which triggers loading of `iso_core.tools.code_analysis_tool`, which imports `crewai.tools.BaseTool`. The `crewai` package is not installed in the current environment.

### Hypotheses
1. **Missing dependency**: `crewai` is listed in `iso-core/requirements.txt` but not installed in the active venv/conda environment.
2. **Wrong environment**: Tests are run from a different Python environment than the one where iso-core dependencies were installed.
3. **Optional dependency**: `crewai` may be intended as optional; if so, tools that depend on it should be loaded lazily or guarded.

### Recommended Fixes
- Install full iso-core deps: `pip install -r requirements.txt` from the iso-core directory.
- Or use a dedicated venv for iso-core with all dependencies installed.
- Or make crewai optional and skip/lazy-load tools that require it.

---

## 2. iso-dev: test_run_workflow (2 failures)

### Failures
- `tests/test_main_simple.py::test_run_workflow`
- `tests/test_main_with_fixture.py::test_run_workflow`

### Error
```
assert response.status_code == 200
AssertionError: assert 400 == 200
  where 400 = <Response [400 Bad Request]>.status_code
```

### Root Cause
`POST /workflows/{id}/run` returns 400 when the workflow has no agents. The route (around line 288–294 in `app/routers/workflows.py`) does:

```python
agent_ids = db_workflow.get_agent_ids()
if not agent_ids:
    raise HTTPException(
        status_code=400, 
        detail="Workflow has no agents assigned. Cannot execute."
    )
```

Both tests create workflows with only `Workflow(name="Test Workflow")` and never assign agents. `agent_ids` is empty, so the endpoint returns 400.

### Hypotheses
1. **Test design**: Tests were written before the "workflow must have agents" rule existed.
2. **Schema expectation**: Tests assume any workflow can be run; the API now enforces agent assignment.
3. **Fixture mismatch**: `test_main_with_fixture` uses a workflow fixture that does not include agents.

### Recommended Fixes
- Add at least one agent to the workflow before running, e.g.:
  - Create an agent, then create a workflow with `agents=[agent.agent_id]` (or equivalent schema).
  - Or use `db_workflow.set_agent_ids([agent.agent_id])` after creating the workflow.
- Or adjust the API so workflows without agents return a different status (e.g. 422) with a clearer message for tests.

---

## 3. taskmanagerRPG: Conftest Import Error

### Failure
```
ImportError while loading conftest
'...\taskmanagerRPG\tests\conftest.py'
...
sqlalchemy.exc.InvalidRequestError: Table 'users' is already defined for this MetaData instance. 
Specify 'extend_existing=True' to redefine options and columns on an existing Table object.
```

### Root Cause
Multiple models define the same `users` table under the same SQLAlchemy `MetaData` instance. When conftest imports the app, those models are loaded and the second definition conflicts with the first.

### Hypotheses
1. **Duplicate models**: Two model classes both map to `users` (e.g. in different modules).
2. **Import order**: Conftest or app imports cause models to be registered twice.
3. **Legacy migrations**: An older schema or migration still defines `users`; newer models conflict with it.

### Recommended Fixes
- Add `__table_args__ = {'extend_existing': True}` to the `User` model if redefinition is intentional.
- Unify to a single `User` model and remove the duplicate definition.
- Audit imports so the `users` table is defined only once in the same MetaData.

---

## 4. iso-cli: All Tests Passing

176 tests pass with no failures. No action required.

---

## Summary of Hypotheses by Category

| Category | Count | Primary Hypothesis |
|----------|-------|--------------------|
| Missing / wrong dependencies | 1 | iso-core: crewai not installed |
| Test–API contract mismatch | 1 | iso-dev: tests omit agents required by API |
| Schema / model conflicts | 1 | taskmanagerRPG: duplicate `users` table |

---

## Next Steps (Suggested Priority)

1. **iso-core**: Install `crewai` and other iso-core dependencies, then re-run tests.
2. **iso-dev**: Update workflow run tests to create workflows with at least one agent.
3. **taskmanagerRPG**: Resolve duplicate `users` table definition (deduplicate or use `extend_existing`).
