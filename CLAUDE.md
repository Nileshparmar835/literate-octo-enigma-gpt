# Full-video entry point

[Camera and acting guide](docs/Direction.md) · [Eight-shot example](docs/Chham-Opening.jpg). Before planning a new film, study the action and camera together. Use the shared renderer and check direction.json before delivery.

When the user requests an animation or invokes /direct-classic, open .claude/skills/direct-classic/SKILL.md and CLASSIC.md first. Execute the commands from the repository root. Use [stage-classic](.claude/skills/stage-classic/SKILL.md) and the shared Ghanti code. Keep the classic illustrated figures and original rendering pipeline across genres. Example-specific rebuild commands in README.md and STUDIO.md are only for reproducing those examples. Use the current episode slug for new work.

# New animated episodes

For a full video begin with direct-classic. Default to everyday Hindi narration (follow everyday-hindi-narration before any voice take) and the original illustrated look across all genres. Consult the relevant stage instructions below as needed. Render videos at 720×1280 (HD from classic.py), not 1080×1920; the user upscales in editing. Keep a FRAMING.md (per-shot camera table) and VOICE.md (voice settings) in every episode folder for later reuse. Keep existing examples intact.

- [direct-classic](.claude/skills/direct-classic/SKILL.md) — Direct a new illustrated Hindi episode from a topic, script or reference clip.
- [everyday-hindi-narration](.claude/skills/everyday-hindi-narration/SKILL.md) — Mandatory for every Hindi video: write narration in plain daily-life words (चिड़िया, कबूतर), never literary ones. Apply before recording voice.
- [match-classic](.claude/skills/match-classic/SKILL.md) — Keep the reference drawing and camera style consistent across genres.
- [direct-horror](.claude/skills/direct-horror/SKILL.md) — Stage a scary story with a readable ending in the familiar illustrated style.
- [direct-mystery](.claude/skills/direct-mystery/SKILL.md) — Stage clues, a plausible false lead and the final visual proof.
- [direct-fiction](.claude/skills/direct-fiction/SKILL.md) — Direct everyday fiction, travel, friendship, comedy and emotional stories.
- [perform-horror](.claude/skills/perform-horror/SKILL.md) — Shape a restrained, expressive Hindi horror read with local Supertonic.
- [score-horror](.claude/skills/score-horror/SKILL.md) — Place original effects and silence around a horror performance.
- [review-classic](.claude/skills/review-classic/SKILL.md) — Verify a finished illustrated episode and its narration before release.

# Chowk Classic
 
For script requests read STORY.md and use [write-original-story](.claude/skills/write-original-story/SKILL.md) followed by [audit-mystery](.claude/skills/audit-mystery/SKILL.md). Use these before any film-specific instructions below. Keep new outputs separate from the existing movie.

Read README.md. Start with the reference sheets and identify the clue, camera view and reaction for every beat. Default to illustrated backgrounds and outlined figures. For Hindi voiced episodes use [narrate-hindi](.claude/skills/narrate-hindi/SKILL.md) and voice/README.md. Keep script-only drafts silent.

- [Research a Hindi fiction premise](.claude/skills/research-premise/SKILL.md)
- [Write an everyday Hindi mystery](.claude/skills/write-hindi-fiction/SKILL.md)
- [Plan cuts from story beats](.claude/skills/direct-storyboard/SKILL.md)
- [Design distinct locations](.claude/skills/plan-locations/SKILL.md)
- [Construct layered sets](.claude/skills/build-set/SKILL.md)
- [Differentiate recurring friends](.claude/skills/design-cast/SKILL.md)
- [Block character performances](.claude/skills/animate-acting/SKILL.md)
- [Show the cause of an event](.claude/skills/animate-cutaway/SKILL.md)
- [Choose lenses and framing](.claude/skills/plan-camera/SKILL.md)
- [Stage depth cues](.claude/skills/stage-parallax/SKILL.md)
- [Balance the finished frame](.claude/skills/light-and-composite/SKILL.md)
- [Score travel scenes without narration](.claude/skills/score-travel/SKILL.md)
- [Measure supplied MP4s](.claude/skills/measure-references/SKILL.md)
- [Screen for repeated backgrounds](.claude/skills/check-backgrounds/SKILL.md)
- [Render a vertical episode](.claude/skills/render-episode/SKILL.md)
- [Review delivery](.claude/skills/review-episode/SKILL.md)
- [Design believable layered geography](.claude/skills/environment-architect/SKILL.md)
- [Direct moving layered cameras](.claude/skills/cinematic-camera-director/SKILL.md)
- [Solve articulated grips](.claude/skills/character-rigging/SKILL.md)
- [Direct eye and brow changes](.claude/skills/facial-expression-director/SKILL.md)
- [Tune vehicle motion](.claude/skills/vehicle-physics/SKILL.md)
- [Animate light changes](.claude/skills/dynamic-lighting/SKILL.md)
- [Diagnose directional shadows](.claude/skills/shadow-simulation/SKILL.md)
- [Stage extras](.claude/skills/crowd-animation/SKILL.md)
- [Animate secondary motion](.claude/skills/cloth-hair-movement/SKILL.md)
- [Vary procedural assets](.claude/skills/procedural-asset-generation/SKILL.md)
- [Direct focus pulls](.claude/skills/depth-of-field/SKILL.md)
- [Control directional shutter](.claude/skills/motion-blur/SKILL.md)
- [Maintain action continuity](.claude/skills/scene-continuity/SKILL.md)
- [Inspect visual defects](.claude/skills/visual-quality-inspector/SKILL.md)
- [Compare against reference motion](.claude/skills/reference-similarity-analysis/SKILL.md)
