do
  patch_python({ name = "^Items$" }, function(_, _, source)
    local code = { source, "import Scrap" }

    for _, pack in ipairs(loaded_packed()) do
      local mod = pack:lower():gsub("\\", "/"):match("^mods/([%w_]+)%.packed$")

      if mod then
        local file = "mods/" .. mod .. "/init.py"

        table.insert(code, string.format([[
if Scrap.FileExist("Scripts/%s"):
    Scrap.PreloadLibrary("Mod_%s", "%sc")
]], file, mod, file))
      end
    end

    return table.concat(code, "\n")
  end)
end
