import pytest

from src.manager import Manager
from src.models import ApartmentEvent, Parameters


def test_apartment_events_from_json_file():
    events = ApartmentEvent.from_json_file(Parameters().apartment_events_json_path)
    assert len(events) == 3
    assert all(isinstance(event, ApartmentEvent) for event in events)
    assert events[1].tenant == "tenant-1"
    assert events[2].amount_pln is None
    assert all(event.solved is False for event in events)


def test_load_additional_data():
    manager = Manager(Parameters())
    assert manager.apartment_events == []

    manager.load_additional_data()
    assert len(manager.apartment_events) == 3


def test_generate_apartment_events_report():
    manager = Manager(Parameters())
    manager.load_additional_data()
    manager.apartment_events[0].solved = True

    unsolved = manager.generate_apartment_events_report('apart-polanka')
    assert len(unsolved) == 2
    assert all(not event.solved for event in unsolved)

    all_events = manager.generate_apartment_events_report('apart-polanka', only_unsolved=False)
    assert len(all_events) == 3


def test_generate_apartment_events_report_wrong_apartment():
    manager = Manager(Parameters())
    manager.load_additional_data()

    with pytest.raises(ValueError):
        manager.generate_apartment_events_report('apart-unknown')
