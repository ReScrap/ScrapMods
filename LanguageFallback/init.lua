do
  patch_python({ name = "^[Mm]enu" }, function(name, path, code)
    local new_code
    local nl = code:find("\r\n", 1, true) and "\r\n" or "\n"

    local n_y2
    new_code, n_y2 = code:gsub(
      "backfunc, YStart=MainMenuYStart%)",
      "backfunc, YStart=MainMenuYStart - 45)"
    )

    local n_y1
    new_code, n_y1 = new_code:gsub(
      "backfunc, YStart=MainMenuYStart %+ 25%)",
      "backfunc, YStart=MainMenuYStart)"
    )

    local n_entry
    new_code, n_entry = new_code:gsub(
      '(\n([ \t]*)%[Scrap%.GetLangStr%("Menu_Multiplayer"%),"PCMenu%.MultiPlayerMenu"%],)',
      '%1' .. nl .. '%2["Mods", "Menu.ModsMenu"],'
    )

    local n_handler = 0

    if n_entry > 0 then
      new_code = new_code .. nl .. table.concat({
        "",
        "# ==== ScrapModLoader: Mods menu ====",
        "def ModsMenu(id, control):",
        "\tStartNewMenu(id)",
        "\toptions = (",
        '\t\t["No mods installed yet", "Menu.DummyFunc"],',
        '\t\t[Scrap.GetLangStr("Menu_Back"), "Menu.MainMenu"],',
        "\t)",
        '\tVerticalMenu(id, "Mods", options, "Menu.MainMenu", YStart=SubMenuYStart)',
        "\tDrawBackSubMenu(id)",
        "",
      }, nl)

      n_handler = 1
    end

    print(string.format(
      "[patch] %s (%s): yshift=%d/%d entry=%d handler=%d",
      name, path, n_y1, n_y2, n_entry, n_handler))
    return new_code
  end)
end
