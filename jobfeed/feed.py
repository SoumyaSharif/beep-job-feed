"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    if not isinstance(city, str):
        return city

    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not isinstance(experience, str) or not experience.strip():
        return None

    e = experience.casefold()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int,nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = []

    for job in jobs:
        if fresher_only and not is_fresher(job):
            continue

        if city and normalize_city(job.get("city", "")) != normalize_city(city):
            continue

        if role_contains and role_contains.casefold() not in job.get("title", "").casefold():
            continue

        results.append(job)

    return sorted(
        results,
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []

    for j in jobs:
        k = tuple(
            str(j.get(field) or "").strip().casefold()
            for field in ("company", "title", "city")
        )

        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]
