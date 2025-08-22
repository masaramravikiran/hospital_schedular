
# A simple slot manager that tracks capacity per hospital per hour.
# Internally uses dict of dict: hospital_id -> hour_index -> remaining_slots

from collections import defaultdict

class SlotManager:
    def __init__(self, hospitals, horizon_hours=24, base_hour=None):
        # hospitals: list of Hospital objects
        self.hospitals = {h.id: h for h in hospitals}
        self.horizon = horizon_hours
        # base_hour is the datetime representing index 0; if None, scheduler will set it from earliest arrival
        self.base_hour = base_hour
        # slots[hospital_id][hour_index] = remaining capacity
        self.slots = defaultdict(lambda: defaultdict(int))

    def init_slots(self, base_hour):
        self.base_hour = base_hour
        for h in self.hospitals.values():
            for i in range(self.horizon):
                self.slots[h.id][i] = h.capacity_per_hour

    def allocate(self, hospital_id, hour_index):
        if hour_index < 0 or hour_index >= self.horizon:
            return False
        if self.slots[hospital_id][hour_index] > 0:
            self.slots[hospital_id][hour_index] -= 1
            return True
        return False

    def get_remaining(self, hospital_id, hour_index):
        return self.slots[hospital_id].get(hour_index, 0)
