"""Docs page settings for the Codeforces service.

Only values that differ per service belong here. Rendering and routes live in
``routes/docs_shared.py``, which is byte-identical in every stats API repository.
"""

from core.cache_control import BROWSER_MAX_AGE_SECONDS, CDN_MAX_AGE_SECONDS
from core.config import cache_rate_limit_settings as limits
from routes.docs_shared import (
    Endpoint,
    Limits,
    Param,
    Site,
    build_docs_router,
    heatmap_params,
    svg_params,
)
from services.stats_svg import SVG_CACHE_SECONDS

# Real responses from 26 December 2026, with long lists cut short.
EXAMPLES = {
    "/{userid}": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "totalSolved": 3068,
            "totalActiveDays": 0,
            "totalContests": 541,
            "currentRating": 3408.0,
            "maxRating": 4009.0,
            "rank": "legendary grandmaster",
            "badgesCount": 0,
        },
    },
    "/{userid}/profile": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "displayName": "Gennady Korotkevich",
            "username": "tourist",
            "avatar": "https://userpic.codeforces.org/422/title/50a270ed4a722867.jpg",
            "country": "Belarus",
            "countryFlag": None,
            "institution": "ITMO University",
            "company": None,
            "bio": None,
            "websites": [],
            "social": {"github": None, "twitter": None, "linkedin": None},
            "verified": False,
        },
    },
    "/{userid}/stats": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "totalSolved": 3068,
            "totalQuestions": None,
            "acceptanceRate": None,
            "byDifficulty": {},
            "topicAnalysis": [
                {"topic": "greedy", "count": 962},
                {"topic": "math", "count": 933},
                {"topic": "dp", "count": 721},
            ],
        },
    },
    "/{userid}/topics": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": [{"topic": "greedy", "count": 962}, {"topic": "math", "count": 933}, {"topic": "dp", "count": 721}],
    },
    "/{userid}/contests": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "count": 541,
            "rating": 3408.0,
            "maxRating": 4009.0,
            "rank": "legendary grandmaster",
            "globalRanking": None,
            "topPercentage": None,
            "history": [
                {
                    "name": "Codeforces Beta Round 2",
                    "date": "2010-02-25",
                    "timestamp": 1267124400,
                    "rating": 1602.0,
                    "ranking": 14,
                    "problemsSolved": None,
                    "totalProblems": None,
                },
            ],
        },
    },
    "/{userid}/rating": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "current": 3408.0,
            "max": 4009.0,
            "history": [{"timestamp": 1267124400, "rating": 1602.0, "contestName": "Codeforces Beta Round 2"}],
        },
    },
    "/{userid}/heatmap": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {
            "totalSubmissions": 5529,
            "totalActiveDays": 559,
            "currentStreak": 0,
            "longestStreak": 5,
            "maxDailySubmissions": 520,
            "firstActiveDate": "2010-02-25",
            "lastActiveDate": "2026-12-07",
            "dailyContributions": [{"date": "2010-02-25", "count": 11, "level": 1}],
            "yearlyContributions": [{"year": 2010, "totalSubmissions": 222, "activeDays": 28}],
            "availableYears": [2026, 2025, 2024],
            "view": "all",
            "year": None,
            "startDate": "2010-02-25",
            "endDate": "2026-12-07",
        },
    },
    "/{userid}/badges": {
        "status": "success",
        "message": "retrieved",
        "platform": "codeforces",
        "username": "tourist",
        "cached": False,
        "data": {"count": 0, "active": None, "list": []},
    },
}

SITE = Site(
    key="codeforces",
    name="Codeforces",
    accent="#4f8df7",
    origin="https://codeforces-stats.tashif.codes",
    repo="tashifkhan/CodeForces-API",
    param="userid",
    handle="handle",
    sample="tourist",
    title="Codeforces Stats API: rating, contests and solved tags",
    description=(
        "Free REST API for Codeforces handles. Get rating history, contest results, solved problems "
        "by tag and heatmaps as JSON, or an SVG stats card for a README."
    ),
    lede=(
        "Look up any Codeforces handle over REST. You get the rating and rank, every contest, solved "
        "problems by tag and a daily submission heatmap."
    ),
    about=(
        "The data comes from the official Codeforces API. This service combines several of its calls, "
        "counts solved problems and tags, and builds the heatmap for you."
    ),
    quickstart="/{userid}/profile",
    platform_owner="Codeforces",
    card_shows="the total solved count and the most solved tags",
    exclude_what="tags",
    examples_date="26 December 2026",
    limits=Limits(
        ip_requests=limits.rate_limit_ip_requests,
        handle_requests=limits.rate_limit_handle_requests,
        window_seconds=limits.rate_limit_window_seconds,
        unknown_ttl=limits.invalid_user_cache_ttl_seconds,
        unknown_ip_requests=limits.invalid_rate_limit_ip_requests,
        unknown_handle_requests=limits.invalid_rate_limit_handle_requests,
        unknown_window_seconds=limits.invalid_rate_limit_window_seconds,
        backoff_base=limits.rate_limit_backoff_base_seconds,
        backoff_max=limits.rate_limit_backoff_max_seconds,
        store_ttl=limits.cache_ttl_seconds,
        svg_store_ttl=SVG_CACHE_SECONDS,
        browser_ttl=BROWSER_MAX_AGE_SECONDS,
        cdn_ttl=CDN_MAX_AGE_SECONDS,
    ),
    legacy_fields=True,
    endpoints=(
        Endpoint(
            "/{userid}",
            "Summary",
            (
                "Solved count, active days, contests, current and highest rating, and rank in one "
                "response."
            ),
            example=EXAMPLES["/{userid}"],
        ),
        Endpoint(
            "/{userid}/profile",
            "Profile",
            "Display name, avatar, country and organization.",
            example=EXAMPLES["/{userid}/profile"],
        ),
        Endpoint(
            "/{userid}/stats",
            "Solved problems",
            "Total problems solved and solved counts per problem tag.",
            example=EXAMPLES["/{userid}/stats"],
        ),
        Endpoint(
            "/{userid}/stats/svg",
            "SVG stats card",
            "The solved count and top tags drawn as an image for a README.",
            query=svg_params("tags"),
        ),
        Endpoint(
            "/{userid}/topics",
            "Solved tags",
            "Solved problems for each Codeforces tag, highest first.",
            example=EXAMPLES["/{userid}/topics"],
        ),
        Endpoint(
            "/{userid}/contests",
            "Contest history",
            "Every contest with its name, date, rating, ranking and problems solved.",
            example=EXAMPLES["/{userid}/contests"],
        ),
        Endpoint(
            "/{userid}/rating",
            "Rating history",
            "Current and highest rating with one point per rated contest.",
            example=EXAMPLES["/{userid}/rating"],
        ),
        Endpoint(
            "/{userid}/heatmap",
            "Submission heatmap",
            (
                "Submissions per day with a level from 0 to 4, streaks, active days and yearly "
                "totals."
            ),
            query=heatmap_params(),
            example=EXAMPLES["/{userid}/heatmap"],
        ),
        Endpoint(
            "/{userid}/badges",
            "Badges",
            (
                "Always an empty list, because Codeforces has no badges. The path exists so one "
                "client can call the same routes on every platform."
            ),
            example=EXAMPLES["/{userid}/badges"],
        ),
    ),
    legacy=(
        Endpoint(
            "/contests/upcoming",
            "Upcoming contests",
            "Codeforces contests that have not started yet.",
            query=(Param("gym", "boolean", "`true` lists gym contests as well.", default=False),),
            envelope=False,
        ),
        Endpoint(
            "/multi/{userids}",
            "Several users at once",
            "Profile and rating for several handles in one request.",
            envelope=False,
        ),
        Endpoint(
            "/users/common-contests/{userids}",
            "Common contests",
            "Contests that all of the given handles took part in.",
            envelope=False,
        ),
        Endpoint(
            "/{userid}/basic",
            "Basic profile",
            "Use `/{userid}/profile` in new code.",
        ),
        Endpoint(
            "/{userid}/solved",
            "Solved count",
            "Use `/{userid}/stats` in new code.",
        ),
    ),
)

router = build_docs_router(SITE)
docs_router = router
