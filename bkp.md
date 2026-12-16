[project]
name = "facility-manager-monorepo"
version = "0.1.0"
requires-python = ">=3.15"
dependencies = []

[tool.uv.workspace]
members = [
    "core/controller",
    "core/model",
    "core/view",
    "app/professor-reference-app",
    "core/shared",
    "core/repository",
]

[tool.ruff]
line-length = 79
indent-width = 4

[tool.ruff.lint]
select = ["E", "W", "F", "I", "N", "A", "ICN"]

[tool.ruff.lint.pep8-naming]
extend-ignore-names = ["X", "X_train", "X_test"]
classmethod-decorators = [
    "classmethod",
    "pydantic.validator",
    "pydantic.field_validator",
]

[tool.ruff.format]
indent-style = "space"
quote-style = "double"
line-ending = "auto"

