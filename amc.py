
def get_world_time():
    selected_offset = world_timezones.get(world_time_var.get(), 0)
    world_time = datetime.now() + timedelta(hours=selected_offset)
    world_time_label.config(text=world_time.strftime("%I:%M:%S %p"))
def get_local_time():
    return datetime.now().strftime("%I:%M:%S %p")