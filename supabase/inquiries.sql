-- Applied to Supabase project marketreadyiq (dlwpxhkjpbkqwdqygjfb) on 2026-12-07 as migration create_inquiries.
create table if not exists public.inquiries (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  company text not null check (char_length(company) <= 2000),
  name text not null check (char_length(name) <= 2000),
  email text not null check (char_length(email) <= 320),
  chat text check (char_length(chat) <= 2000),
  category text check (char_length(category) <= 100),
  need text check (char_length(need) <= 100),
  url text check (char_length(url) <= 2000),
  message text check (char_length(message) <= 5000),
  lang text check (lang in ('zh','en','vi','zh-tw','es-mx','en-in','tr','th','')),  -- widened 2026-12-07 (migration widen_inquiries_lang) for the six market pages
  status text not null default 'new'
);
alter table public.inquiries enable row level security;
-- The website's server function inserts with the publishable key. Insert only: nobody can read leads with that key.
create policy "website can insert inquiries" on public.inquiries for insert to anon with check (status = 'new');
revoke all on public.inquiries from anon;
grant insert (company, name, email, chat, category, need, url, message, lang) on public.inquiries to anon;
