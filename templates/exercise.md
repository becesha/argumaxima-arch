<!-- TASK.md of one cpp-lab exercise: REC/exercises/EX-NNN-<slug>/TASK.md. Tests live next to it and run with ctest. -->
# EX-NNN: <title>

- **Date:** YYYY-MM-DD · **Lesson or source:** <course lesson, skill-map topic, or Max's idea>
- **Step:** PC | board Linux | MCU
- **Goal:** what Max can do after it, in one sentence
- **Why:** what it is for (the board, the course, a debt)
- **Limits:** real ones only, e.g. no heap, RAM budget, time per call

## Prediction

Max's words before the first run: what the code will print or how it will fail.

## Tests

Written by Claude from the goal, confirmed by Max («тесты ок») before he writes code. Files:
- `test_*.cpp`: GoogleTest cases;
- `<name>.hpp`: signatures only, each body returns a default value (`return {};`), so the tests build and fail; Max fills the bodies;
- `CMakeLists.txt`: `find_package(GTest REQUIRED)`, the test target linked to `GTest::gtest_main`, `include(GoogleTest)` and `gtest_discover_tests(<target>)`.

## Finish

Done when passing `ctest` output is in the chat. No `/goal` while Max writes: it keeps Claude working on its own. For Claude's part only: `/goal tests in exercises/EX-NNN-<slug> build against the stub header and fail with the expected messages, no function body written, or stop after N turns`

## Result

- **Passed:** date, ctest line
- **Prediction held:** yes | no, what differed and why
- **Code by:** Max | mixed (which parts) · **Debts:** D-NNN or none
