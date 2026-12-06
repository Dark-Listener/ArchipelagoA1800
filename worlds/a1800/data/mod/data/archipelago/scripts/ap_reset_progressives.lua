if g_meta_product_receive_guids  == nil then
    console.startScript("data/archipelago/scripts/data.lua")
end

for _, guid in ipairs(g_meta_product_receive_guids) do
    local current_amount = ts.Economy.MetaStorage.GetStorageAmount(guid)
    ts.Economy.MetaStorage.AddAmount(guid, -1 * current_amount)
end
