g_location_data_by_guid = {
{% for location_guid, (_, is_unlocked) in location_data_by_guid.items() %}
    { {{ location_guid }}, {{ is_unlocked }} },
{% endfor %}
    { {{ victory_guid }}, False },
}

g_item_data_by_guid = {
{% for item_guid, (_, is_unlocked) in item_data_by_guid.items() %}
    { {{ item_guid }}, {{ is_unlocked }} },
{% endfor %}
}

g_settled_region_by_guid = {
{% for region_settled_guid, (_, is_settled) in settled_region_by_guid.items() %}
    { {{ region_settled_guid }}, {{ is_settled }} },
{% endfor %}
}

g_guids_by_ap_code = {
{% for ap_code, item_guid in guids_by_ap_code.items() %}
    [{{ ap_code }}] = {
        ["item_guid"] = {{ item_guid or 0 }},
        ["notification_trigger_guid"] = {{ (item_notification_triggers_by_ap_code[ap_code].guid or 0) if ap_code in item_notification_triggers_by_ap_code else 0 }},
        ["int_local_guid"] = {{ meta_products_by_name["int_local_{}".format(ap_code)] or 0 }},
        ["int_receive_guid"] = {{ meta_products_by_name["int_receive_{}".format(ap_code)] or 0 }},
    },
{% endfor %}
}

g_meta_product_receive_guids = {
{% for name, guid in meta_products_by_name.items() %}
{% if "int_receive_" in name %}
    {{ guid }},
{% endif %}
{% endfor %}
}
