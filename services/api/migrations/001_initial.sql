-- Initial MVP schema for Midmar
create table if not exists animals (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists species (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists pedigrees (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists identifiers (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists genetic_marker_placeholders (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists races (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists race_entries (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists splits (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists track_conditions (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists show_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists show_scores (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists breeding_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists vet_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists training_sessions (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists auctions (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists price_indices (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists analytics_runs (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
