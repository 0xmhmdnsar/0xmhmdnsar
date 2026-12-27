"""Regenerate the dynamic assets (stats + contribution grid).

Called daily by .github/workflows/update-profile.yml.
Static assets are built by build_banner.py / build_misc.py /
build_coder.py / build_projects.py.
"""
import contribution
import stats

if __name__ == "__main__":
    try:
        stats.render(stats.fetch())
    except Exception as e:
        print(f"stats: keeping existing file ({e})")
    try:
        contribution.render(contribution.fetch_levels())
    except Exception as e:
        print(f"contribution: keeping existing file ({e})")
