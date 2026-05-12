# ecomm360 fork of Velxio

This branch (`ecomm360`) carries the minimum set of patches needed to embed
Velxio as an iframe inside [Circuit Estimate](https://github.com/ecomm360-sl/circuit-estimate)
without the cross-origin/auth issues that the upstream defaults create.

## What changed vs upstream

| File | Change | Why |
|---|---|---|
| `docker/nginx.conf` | Removed `X-Frame-Options: SAMEORIGIN` | Allows iframe embedding from another origin. |
| `backend/app/core/config.py` | Added `COOKIE_SAMESITE` and `EXTRA_CORS_ORIGINS` settings | Lets the cookie travel cross-site (`SameSite=None`) and lets partner origins call the API. |
| `backend/app/api/routes/auth.py` | `_set_auth_cookie` reads `COOKIE_SAMESITE` instead of hardcoding `"lax"` | Wired up the new setting. |
| `backend/app/core/dependencies.py` | `get_current_user` accepts the JWT from cookie, `?token=` query param, or `Authorization: Bearer` header | Iframe hosts that can't share cross-site cookies can pass the token explicitly. |
| `backend/app/main.py` | CORS allow_origins extended from `EXTRA_CORS_ORIGINS` | Partner frontends can talk to `/api` with credentials. |
| `.github/workflows/ecomm360-publish.yml` | New workflow | Builds `ghcr.io/ecomm360-sl/velxio:ecomm360` on every push to this branch. |

No code outside the files above was touched. The upstream behaviour
(SameOrigin frames, lax cookie, cookie-only auth) is the default if you
leave the new env vars at their defaults.

## Recommended env vars for Circuit Estimate integration

```
COOKIE_SECURE=true
COOKIE_SAMESITE=none
EXTRA_CORS_ORIGINS=https://circuit-estimate.ecomm360.net
```

`COOKIE_SAMESITE=none` requires `COOKIE_SECURE=true` and HTTPS on both
sides — browsers reject the cookie otherwise.

## Keeping in sync with upstream

```bash
git remote add upstream https://github.com/davidmonterocrespo24/velxio.git
git fetch upstream
git checkout master
git merge upstream/master
git push origin master

# Now rebase our patches on top
git checkout ecomm360
git rebase master
# resolve conflicts (rare — patches are small and in stable files)
git push --force-with-lease origin ecomm360
```

The GitHub Action rebuilds the image automatically on the next push.
