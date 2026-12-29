-- 045: feedback can also be a complaint (the founder, 2026-12-29: "make it feedback/complaints"). Safe to run more than once.
-- The list of kinds only grows, so every message already stored stays as it is.
alter table public.feedback drop constraint if exists feedback_kind_check,
  add constraint feedback_kind_check check (kind in ('idea', 'issue', 'complaint', 'feature', 'comment'));
