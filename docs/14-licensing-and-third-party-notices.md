# Licensing and Third-Party Notices

## OpAstro License

OpAstro is licensed under the GNU Affero General Public License, version 3
only (`AGPL-3.0-only`). The full license text is in the repository's root
[`LICENSE`](../LICENSE) file. The license applies to the OpAstro source and
the in-repository rules and data unless a file carries a separate notice.

The same license selection applies when OpAstro is run as a network service.
Please read AGPL section 13 and the complete license before deploying a
modified version as a service.

## Swiss Ephemeris

The calculation engine uses Swiss Ephemeris through the `pyswisseph`
dependency and includes the `seas_18.se1` and `s136199s.se1` data files.
Astrodienst's upstream notice states that Swiss Ephemeris is available under
either the GNU AGPL or the Swiss Ephemeris Professional License. This project
selects the AGPL route and licenses the combined OpAstro project under
AGPL-3.0-only. The complete upstream notice is preserved in
[`15-swiss-ephemeris-upstream-notice.md`](./15-swiss-ephemeris-upstream-notice.md).

Upstream references:

- [Swiss Ephemeris licensing](https://www.astro.com/swisseph/swisseph.htm)
- [Swiss Ephemeris source and license notice](https://github.com/aloistr/swisseph)

## PySwissEph

`pyswisseph` is installed as a dependency and is not vendored in this
repository. Its upstream project identifies PySwissEph as GNU AGPL version 3
or later. See the [PySwissEph source and license](https://github.com/astrorigin/pyswisseph)
and the attribution above.

## Distribution Contents

The source distribution and wheel include the OpAstro AGPL license and these
third-party notices. The bundled Swiss Ephemeris data files remain subject to
the upstream notice preserved with this project. Do not remove that notice
when redistributing the package.
