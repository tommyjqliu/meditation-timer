import pytest
from timer import CountdownTimer


def test_initial_remaining():
    t = CountdownTimer(300)
    assert t.remaining == 300


def test_initial_not_running():
    t = CountdownTimer(300)
    assert not t.running


def test_initial_not_done():
    t = CountdownTimer(300)
    assert not t.is_done


def test_display_minutes_seconds():
    t = CountdownTimer(305)
    assert t.display == "05:05"


def test_display_zero():
    t = CountdownTimer(0)
    assert t.display == "00:00"


def test_tick_when_running():
    t = CountdownTimer(300)
    t.start()
    t.tick()
    assert t.remaining == 299


def test_tick_when_not_running():
    t = CountdownTimer(300)
    t.tick()
    assert t.remaining == 300


def test_tick_stops_at_zero():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    assert t.remaining == 0


def test_no_negative_remaining():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    t.tick()
    assert t.remaining == 0


def test_is_done_when_zero():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    assert t.is_done


def test_start_does_nothing_when_done():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    t.start()
    assert t.remaining == 0
    assert not t.running


def test_pause():
    t = CountdownTimer(300)
    t.start()
    t.pause()
    assert not t.running


def test_reset_restores_total():
    t = CountdownTimer(300)
    t.start()
    t.tick()
    t.reset()
    assert t.remaining == 300


def test_reset_stops_running():
    t = CountdownTimer(300)
    t.start()
    t.reset()
    assert not t.running
