# Ways of Science narration (Season 1)

- `narration.py`: every narrator line, with the shot it goes in and the line it plays before. Plus each episode's cold-open cliffhanger (`c0`, a new `tease` shot after the cold open, as in Episode 2).
- `NARRATION.md`: each episode's full script with the narration woven in (built by `python3 build_md.py`).

Scripts only. Nothing is voiced, wired into `framework/stories/`, or rendered yet. Episode 2's lines n1 to n10 and c0 match branch `claude/project-thread-evl4fs`, where they are already voiced; n11 is new.
To wire in: add each line to the story's `EP.lines`, add its id to the shot's `lines=[...]`, add the `tease` shot, and let `end()` in `sci/kit.py` take extra lines before Chipku's last one.
