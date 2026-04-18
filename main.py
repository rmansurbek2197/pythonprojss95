class ConflictResolver:
    def __init__(self):
        self.conflicts = []

    def add_conflict(self, conflict):
        self.conflicts.append(conflict)

    def resolve_conflicts(self):
        resolved_conflicts = []
        for conflict in self.conflicts:
            if conflict['type'] == 'read_write':
                resolved_conflicts.append(self.resolve_read_write_conflict(conflict))
            elif conflict['type'] == 'write_write':
                resolved_conflicts.append(self.resolve_write_write_conflict(conflict))
        return resolved_conflicts

    def resolve_read_write_conflict(self, conflict):
        if conflict['read']['priority'] > conflict['write']['priority']:
            return {'type': 'read', 'data': conflict['read']['data']}
        else:
            return {'type': 'write', 'data': conflict['write']['data']}

    def resolve_write_write_conflict(self, conflict):
        if conflict['write1']['priority'] > conflict['write2']['priority']:
            return {'type': 'write', 'data': conflict['write1']['data']}
        else:
            return {'type': 'write', 'data': conflict['write2']['data']}

resolver = ConflictResolver()
resolver.add_conflict({'type': 'read_write', 'read': {'priority': 1, 'data': 'read_data'}, 'write': {'priority': 2, 'data': 'write_data'}})
resolver.add_conflict({'type': 'write_write', 'write1': {'priority': 3, 'data': 'write_data1'}, 'write2': {'priority': 4, 'data': 'write_data2'}})
print(resolver.resolve_conflicts())