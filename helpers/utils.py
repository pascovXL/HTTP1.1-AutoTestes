def prepare_custom_user_data(user_data: dict, custom_field: dict) -> dict:
    modifield_data = user_data.copy()

    for field, value in custom_field.items():
        if field in modifield_data:
            modifield_data[field] = value
        else:
            modifield_data[field] = value

    return modifield_data


def remove_field_from_user_data(user_data: dict, field_to_remove: str) -> dict:
    modifield_data = user_data.copy()

    if field_to_remove in modifield_data:
        del modifield_data[field_to_remove]

    return modifield_data
