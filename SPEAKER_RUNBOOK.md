# Speaker Runbook — "From Notebook to Production"
### VIIT Pune · 2h15m · Cloud Native Pune

This is your minute-by-minute script: what to say, what to type, and what to
do if something breaks. Slide numbers refer to `MLOps_Workshop_Deck.pptx`.

---

## Before You Leave the House (do this the night before, not that morning)

- [ ] Run `python train_model.py` and confirm `model.pkl` is created
- [ ] Run `uvicorn main:app --reload` locally and hit `/docs`, `/health`, `/predict` — confirm all three work
- [ ] Run `docker build -t iris-api .` and `docker run -p 8000:8000 iris-api` locally — confirm the containerized version responds the same way
- [ ] Push this repo to GitHub, confirm the Actions workflow runs green on a push to `main`
- [ ] Launch the EC2 instance in advance — don't provision live. Confirm you can SSH in, `docker pull` your image, `docker run` it, and reach it from your own phone over the public IP
- [ ] **Screen-record every live-demo segment below as a backup**, start to finish, in case venue wifi fails. Keep the recordings on your laptop, not just cloud storage
- [ ] Charge laptop, carry an extension cable (per the proposal's logistics ask), and load slides + terminal + browser tabs before students arrive so switching is instant

---

## 0:00–0:08 — Hook (Slides 1–3)

**Say:** Open with your own real story — a deploy that broke, a 2 AM incident,
something from your 8 months of hands-on work. Land on: *"Everything I'm
about to show you exists because of stories exactly like this one."*

Introduce yourself (Slide 2) in under a minute — your role, Cloud Native
Pune, and that you were in their seat two years ago.

Show the roadmap (Slide 3) and say explicitly: *"Today we're building one
real pipeline, live, end to end. Everything you see on this slide, you'll
watch get built in this room."*

---

## 0:08–0:23 — MLOps & FastAPI concepts (Slides 4–8)

Walk Slides 4–8 at a brisk pace — this is scene-setting, not the core content.
Land the restaurant analogy on Slide 8 clearly: *"Your model is a chef who
can cook. FastAPI is the restaurant — it's what lets anyone actually order."*

**Transition (Slide 9):** "Let's build that restaurant. Switching to the
terminal."

### 🎬 LIVE DEMO 1 — Serving the model with FastAPI (~12 min)

```bash
# Show the trained model already exists (trained earlier, not live)
ls model.pkl

# Show main.py on screen, narrate the /predict function briefly

# Start the API
uvicorn main:app --reload
```

Open a browser to `http://127.0.0.1:8000/docs` — this is the "wait, that's
it?" moment. Show the auto-generated Swagger docs, click "Try it out" on
`/predict`, submit an example:

```json
{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
```

Point out the response — a real prediction, from a real HTTP call. Optionally
also run this from a second terminal for a "this is just an API, I can call
it from anywhere" moment:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

**If wifi/localhost has any issue:** this demo runs entirely on localhost, no
internet needed — it should never fail. If it somehow does, cut to the
recorded backup immediately, don't debug live.

---

## 0:23–0:48 — Docker deep dive (Slides 10–15)

**Concept (12 min).** Land the "works on my machine" pain point (Slide 11)
before anything else — let a few students volunteer their own version of the
story if the room's warm enough. Then the shipping container analogy (Slide
12), image-vs-container (Slide 13), and the Dockerfile anatomy (Slide 14) —
point at each line on screen as you narrate it.

**Quick check before moving on:** ask one student to explain image vs.
container back in their own words.

**Transition (Slide 15):** "Let's put our API in a container."

### 🎬 LIVE DEMO 2 — Containerizing the API (~13 min)

```bash
# Show the Dockerfile on screen first — this matches Slide 14 exactly

# Build the image
docker build -t iris-api .

# Confirm it exists
docker images | grep iris-api

# Run a container from it
docker run -d -p 8000:8000 --name iris-demo iris-api

# Prove it's a real running process
docker ps

# Hit the SAME endpoint — now from inside a container
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}'
```

Say explicitly: *"Same code, same request, same response — but now it's
running inside a portable box that behaves identically anywhere."*

```bash
# Clean up before the next demo
docker stop iris-demo
```

---

## QUIZ 1: Docker (Slides 16–22, ~8 min)

Run through the 5 questions (Slides 17–21) — read each one aloud, take a show
of hands per option before revealing anything. Then show Slide 22 for the
answers and a one-line explanation each. Keep energy up here — it's your
built-in attention reset after a dense demo block.

---

## 0:58–1:20 — CI/CD & GitHub Actions (Slides 23–28)

**Concept (11 min).** Land the assembly-line analogy (Slide 24) tied
directly back to what they just watched: *"You just built that image by
hand. Now imagine doing that by hand every single time anyone on the team
pushes code."* Cover CI/CD definitions (25), the pipeline stages (26),
GitHub Actions (27), and the workflow anatomy (28) — again, point at each
YAML block as you name it.

**Transition (Slide 29):** "Let's automate everything we just did by hand."

### 🎬 LIVE DEMO 3 — Auto-build with GitHub Actions (~11 min)

```bash
# Show .github/workflows/deploy.yml on screen — matches Slide 28

# Make a trivial visible change (e.g. a comment or version bump), then:
git add .
git commit -m "trigger pipeline"
git push origin main
```

Switch to the GitHub repo's **Actions** tab in the browser. Watch the run
live — build, smoke test, push. Narrate each step as logs scroll:
*"This is doing exactly what we did by hand a few minutes ago — automatically,
on every push, forever."*

**If GitHub Actions is slow or venue wifi flakes:** this is your highest-risk
live segment — four things need the network (push, Actions runner, image
push to ghcr.io, and you showing it). Cut to the recorded backup the moment
it stalls past ~20 seconds; don't narrate a spinner.

---

## QUIZ 2: CI/CD & GitHub Actions (Slides 30–36, ~8 min)

Same format as Quiz 1.

---

## 1:20–1:42 — Cloud, EC2 & Airflow (Slides 37–44)

**Concept (11 min).** Rent-vs-own framing for cloud (38), AWS as a catalog
(39), then EC2 vocabulary (40) — instance / key pair / security group, said
as "a locked door that only lets specific traffic through." CodePipeline
(41) is a **one-slide comparison only** — don't get pulled into a deep dive,
it's explicitly a "review" topic. Close with Airflow (44) — the "models go
stale" framing, DAG defined simply.

**Transition (Slide 42):** "Let's put this container on a real server."

### 🎬 LIVE DEMO 4 — Deploying to EC2 (~11 min)

Your EC2 instance should already be running (provisioned the night before —
never provision live).

```bash
# SSH into the already-running instance
ssh -i your-key.pem ubuntu@<EC2_PUBLIC_IP>

# Pull the image GitHub Actions just built and pushed
docker pull ghcr.io/<your-github-username>/iris-api:latest

# Run it
docker run -d -p 8000:8000 ghcr.io/<your-github-username>/iris-api:latest

# Confirm it's up
curl http://localhost:8000/health
```

**The payoff moment:** have students open `http://<EC2_PUBLIC_IP>:8000/docs`
on their own phones, live. Don't rush this — it's the point of the whole
2 hours. A model they watched get wrapped, containerized, auto-built, and
deployed is now reachable by them, personally.

**If EC2 has any issue** (security group misconfigured, instance stopped,
SSH key mismatch) — these are the most common last-minute failures. Cut to
the recording immediately; don't debug AWS live in front of 60 students.

Then show the Airflow DAG file (`dags/retrain_dag.py`) on screen for the
walkthrough — **do not attempt to run Airflow live.** Point at the schedule,
the retrain task, the hand-off to `model.pkl`, and say: *"This is what keeps
the pipeline alive after today — not a one-time deploy."*

---

## QUIZ 3: Cloud, EC2 & Airflow (Slides 45–50, ~8 min)

Same format. This is the last quiz — you can raise the energy a bit ("last
one, make it count").

---

## 1:50–1:58 — Bonus: Runbooks (Slides 51–52)

Quick, low-key section. Land the "2 AM panic vs. calm 10-minute fix" framing
and move on — this doesn't need a demo.

---

## 1:58–2:05 — Recap (Slide 53)

Walk the full pipeline diagram one more time, top to bottom, in under 90
seconds. This is the moment where the whole session should click into a
single mental model for them.

---

## 2:05–2:10 — Careers & how to start

(Not on a slide — deliver this directly to camera/room.) Give a concrete,
unintimidating starting path: Linux basics, Git, one cloud platform's free
tier. Invite them to the next Cloud Native Pune meetup by name, with a link
or QR on screen if you have one handy.

---

## 2:10–2:15 — Q&A + close (Slides 54–55)

Leave real time here — don't let earlier sections eat it. Seed 2-3 questions
yourself if the room is quiet. Close on Slide 55 and remind them to connect
on LinkedIn/Twitter.

---

## Cleanup checklist (after the talk)

```bash
# On your laptop
docker stop iris-demo 2>/dev/null

# On the EC2 instance, if you don't plan to keep it running
docker stop $(docker ps -q)
```

Remember to stop or terminate the EC2 instance afterward if you don't need
it running continuously — AWS bills by the hour even when nobody's watching.
