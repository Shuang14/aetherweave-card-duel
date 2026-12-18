#!/usr/bin/env python3
"""Headless Playwright play-test for Aetherweave (game/index.html)."""

from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
INDEX_URI = (HERE / "game" / "index.html").as_uri()


def main() -> None:
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}")
            if msg.type == "error"
            else None,
        )

        # 1. Load live game without ?shot= query
        page.goto(INDEX_URI, wait_until="load")
        s0 = page.evaluate("window.__AETHERWEAVE__.getState()")
        assert s0["screen"] == "title", f"Expected title screen, got {s0}"
        assert s0["cardPoolSize"] >= 18, f"Expected >= 18 cards, got {s0['cardPoolSize']}"

        # 2. Select Hard then Normal difficulty & press Enter to start
        page.click('[data-diff="hard"]')
        page.click('[data-diff="normal"]')
        page.keyboard.press("Enter")

        s1 = page.evaluate("window.__AETHERWEAVE__.getState()")
        assert s1["screen"] == "table", f"Expected table screen, got {s1}"
        assert s1["turn"] == 1 and s1["activeSide"] == "player"
        assert s1["player"]["life"] == 20 and s1["ai"]["life"] == 20
        assert s1["player"]["energy"] == 1 and s1["player"]["maxEnergy"] == 1
        assert s1["player"]["handCount"] == 5  # 4 opening + 1 Turn 1 draw

        # 3. Play up to 3 full turns: play affordable cards, attack if ready, End Turn, wait for AI
        for expected_turn in (1, 2, 3):
            st = page.evaluate("window.__AETHERWEAVE__.getState()")
            assert st["turn"] == expected_turn, f"Expected turn {expected_turn}, got {st['turn']}"
            assert st["activeSide"] == "player"

            # Try playing any playable card in hand
            playable_cards = page.locator("#player-hand .hand-card.playable")
            if playable_cards.count() > 0:
                before_energy = st["player"]["energy"]
                playable_cards.first.click()
                page.wait_for_timeout(80)
                # If it entered targeting mode, target enemy hero (or press Escape if ally target unavailable)
                if page.locator("#opp-hero.valid-target").count() > 0:
                    page.click("#opp-hero")
                    page.wait_for_timeout(80)
                elif page.locator("#player-board .valid-ally-target").count() > 0:
                    page.locator("#player-board .valid-ally-target").first.click()
                    page.wait_for_timeout(80)
                else:
                    page.keyboard.press("Escape")
                after_play = page.evaluate("window.__AETHERWEAVE__.getState()")
                assert after_play["player"]["energy"] < before_energy, "Expected energy spent after playing card"

            # Try attacking with a ready player creature if any
            ready_units = page.locator("#player-board .board-unit.ready-attacker")
            if ready_units.count() > 0:
                ready_units.first.click()
                page.wait_for_timeout(60)
                valid_enemies = page.locator(".valid-target")
                if valid_enemies.count() > 0:
                    valid_enemies.first.click()
                    page.wait_for_timeout(80)
                else:
                    page.keyboard.press("Escape")

            # Test mute shortcut M and modal toggle ? / Escape
            if expected_turn == 1:
                page.keyboard.press("m")
                page.click("#help-btn")
                page.keyboard.press("Escape")

            # End turn via Enter key or button
            if expected_turn % 2 == 1:
                page.click("#end-turn-btn")
            else:
                page.keyboard.press("Enter")

            # Wait for AI animated turn to finish and return control to player
            page.wait_for_function(
                f"() => {{ const s = window.__AETHERWEAVE__.getState(); "
                f"return (s.activeSide === 'player' && !s.busy && s.turn === {expected_turn + 1}) || s.screen !== 'table'; }}",
                timeout=12000,
            )

        final_state = page.evaluate("window.__AETHERWEAVE__.getState()")
        assert final_state["turn"] == 4, f"Expected turn 4 after 3 AI turns, got {final_state}"
        assert final_state["player"]["maxEnergy"] == 4 and final_state["player"]["energy"] == 4
        assert final_state["stats"]["cardsPlayed"] >= 1, f"Expected >= 1 card played, got {final_state['stats']}"

        # 4. Also test R restart on Victory end screen
        page.goto(f"{INDEX_URI}?shot=victory", wait_until="load")
        sv = page.evaluate("window.__AETHERWEAVE__.getState()")
        assert sv["screen"] == "victory"
        page.keyboard.press("r")
        sr = page.evaluate("window.__AETHERWEAVE__.getState()")
        assert sr["screen"] == "table" and sr["turn"] == 1

        browser.close()

    if errors:
        raise RuntimeError("Console / Page errors during play-test:\n" + "\n".join(errors))

    print(f"Play-test PASSED with 0 console errors! Turn 4 state: {final_state}")


if __name__ == "__main__":
    main()
