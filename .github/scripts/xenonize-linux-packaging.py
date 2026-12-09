#!/usr/bin/env python3
"""Apply Xenon's product identity to the upstream Linux packaging workspace."""

from pathlib import Path

ROOT = Path.cwd()


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def write(path: str, content: str) -> None:
    (ROOT / path).write_text(content, encoding="utf-8")


def replace_all(path: str, replacements: list[tuple[str, str]]) -> str:
    content = read(path)
    for old, new in replacements:
        if old not in content:
            raise SystemExit(f"Expected packaging text not found in {path}: {old!r}")
        content = content.replace(old, new)
    write(path, content)
    return content


def main() -> None:
    desktop = read("package/helium.desktop")
    desktop = desktop.replace("Name=Helium", "Name=Xenon")
    desktop = desktop.replace("Icon=helium", "Icon=xenon")
    write("package/xenon.desktop", desktop)

    wrapper = read("package/helium-wrapper.sh")
    write("package/xenon-wrapper.sh", wrapper)

    appimage_wrapper = read("package/helium-wrapper-appimage.sh")
    appimage_wrapper = appimage_wrapper.replace(
        "/etc/apparmor.d/helium-appimage",
        "/etc/apparmor.d/xenon-appimage",
    )
    appimage_wrapper = appimage_wrapper.replace(
        "helium-appimage", "xenon-appimage"
    )
    appimage_wrapper = appimage_wrapper.replace(
        "the Helium AppImage", "the Xenon AppImage"
    )
    appimage_wrapper = appimage_wrapper.replace(
        "Helium has detected", "Xenon has detected"
    )
    appimage_wrapper = appimage_wrapper.replace(
        "Before Helium can run", "Before Xenon can run"
    )
    appimage_wrapper = appimage_wrapper.replace(
        '"${HERE}"/opt/helium/helium',
        '"${HERE}"/opt/xenon/helium',
    )
    write("package/xenon-wrapper-appimage.sh", appimage_wrapper)

    replace_all("scripts/package.sh", [
        ('_app_dir="$_release_dir/Helium.AppDir"',
         '_app_dir="$_release_dir/Xenon.AppDir"'),
        ('_app_name="helium"', '_app_name="xenon"'),
        ('_update_info="gh-releases-zsync|imputnet|helium-linux|latest|$_app_name-*-$_arch.AppImage.zsync"',
         '_update_info=""'),
        ('cp "$_root_dir/package/helium.desktop" "$_tarball_dir"',
         'cp "$_root_dir/package/xenon.desktop" "$_tarball_dir"\ncp "$_tarball_dir/product_logo_256.png" "$_tarball_dir/xenon.png"'),
        ('cp "$_root_dir/package/helium-wrapper.sh" "$_tarball_dir/helium-wrapper"',
         'cp "$_root_dir/package/xenon-wrapper.sh" "$_tarball_dir/xenon-wrapper"'),
        ('mkdir -p "$_app_dir/opt/helium/"',
         'mkdir -p "$_app_dir/opt/xenon/"'),
        ('cp -r "$_tarball_dir"/* "$_app_dir/opt/helium/"',
         'cp -r "$_tarball_dir"/* "$_app_dir/opt/xenon/"'),
        ('cp "$_root_dir/package/helium.desktop" "$_app_dir"',
         'cp "$_root_dir/package/xenon.desktop" "$_app_dir"'),
        ('cp "$_root_dir/package/helium-wrapper-appimage.sh" "$_app_dir/AppRun"',
         'cp "$_root_dir/package/xenon-wrapper-appimage.sh" "$_app_dir/AppRun"'),
        ('for out in "$_app_dir/helium.png" "${_app_dir}/usr/share/icons/hicolor/256x256/apps/helium.png"; do',
         'for out in "$_app_dir/xenon.png" "${_app_dir}/usr/share/icons/hicolor/256x256/apps/xenon.png"; do'),
        ('cp "${_app_dir}/opt/helium/product_logo_256.png" "$out"',
         'cp "${_app_dir}/opt/xenon/product_logo_256.png" "$out"'),
        ('export APPIMAGETOOL_APP_NAME="Helium"',
         'export APPIMAGETOOL_APP_NAME="Xenon"'),
    ])

    # The executable remains named "helium" internally because Chromium's
    # crash-handler and helper naming is compiled into the upstream binary.
    # User-visible app names, launchers, AppDir paths and release artifacts are
    # Xenon-branded. Do not publish upstream Helium update metadata or signatures.
    package_script = read("scripts/package.sh")
    package_script = package_script.replace(
        '    -u "$_update_info" \\\n', ""
    )
    write("scripts/package.sh", package_script)

    action = read(".github/actions/package/action.yml")
    action = action.replace(
        "Package Xenon as AppImage and tar.xz, upload artifacts",
        "Package Xenon as AppImage and tar.xz, upload artifacts",
    )
    action = action.replace("MAKE_DEB: 1", "MAKE_DEB: 0")
    action = action.replace("Package and sign AppImage with Docker", "Package Xenon AppImage with Docker")
    action = action.replace(
        "bash ./package/docker-package.sh --sign",
        "bash ./package/docker-package.sh",
    )
    action = action.replace("helium-${{ steps.version.outputs.version }}",
                            "xenon-${{ steps.version.outputs.version }}")
    action = action.replace("build/release/helium-${{ steps.version.outputs.version }}",
                            "build/release/xenon-${{ steps.version.outputs.version }}")
    deb_step = action.find("    - name: Upload .deb artifact")
    if deb_step != -1:
        action = action[:deb_step].rstrip() + "\n"
    write(".github/actions/package/action.yml", action)


if __name__ == "__main__":
    main()
