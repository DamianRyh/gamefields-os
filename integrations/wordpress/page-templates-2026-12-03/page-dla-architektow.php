<?php
/**
 * Template Name: Strefa dla Architektów B2B (Gamefields)
 * Template Post Type: page
 *
 * Szablon podstrony B2B dla architektów krajobrazu, urbanistów i biur projektowych
 * dla motywu gamefields (v1.0.45+).
 * Lokalizacja w motywie: gamefields/templates/page-dla-architektow.php
 * Wykorzystuje natywne style (gft.css / gft-standard.css) oraz dane z data/studio-shop.json i lab/.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

get_header();

// Odczyt bazy modeli z pliku data/studio-shop.json w motywie
$shop_json_path = get_template_directory() . '/data/studio-shop.json';
$raw_shop_data  = array();
if ( file_exists( $shop_json_path ) ) {
	$decoded = json_decode( file_get_contents( $shop_json_path ), true );
	if ( is_array( $decoded ) ) {
		$raw_shop_data = $decoded;
	}
}

$arch_models = array(
	array(
		'id'         => 'panna-play',
		'code'       => 'GF-CT-002',
		'name'       => 'Panna Play',
		'shape'      => 'Okrąg Ø ~6,00 m (pow. zabudowy 28,27 m²)',
		'height'     => 'Zmienna: 0,90 m – 1,52 m (łuki nad bramkami)',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 8,0 × 8,0 m)',
		'weight'     => '~540 kg (konstrukcja modułowa skręcana)',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-play.glb',
		'cad_pack'   => 'GF-CT-002_Panna-Play_DWG-SKP-GLB.zip',
		'mount_info' => 'Kotwienie chemiczne M12 do płyty betonowej C25/30 gr. min. 12 cm lub stopy fundamentowe pod nawierzchnią przepuszczalną.',
	),
	array(
		'id'         => 'panna-ring',
		'code'       => 'GF-CT-001',
		'name'       => 'Panna Ring',
		'shape'      => 'Okrąg Ø ~5,00 m (pow. zabudowy 19,63 m²)',
		'height'     => 'Stała: 1,00 m',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 7,0 × 7,0 m)',
		'weight'     => '~420 kg (konstrukcja modułowa skręcana)',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-ring.glb',
		'cad_pack'   => 'GF-CT-001_Panna-Ring_DWG-SKP-GLB.zip',
		'mount_info' => 'Kotwienie do płyty betonowej lub nawierzchni poliuretanowej EPDM na podbudowie betonowej; idealna na patia i dachy garaży.',
	),
	array(
		'id'         => 'panna-octa',
		'code'       => 'GF-CT-008',
		'name'       => 'Panna Octa',
		'shape'      => 'Ośmiokąt foremny 4,96 m między bokami (pow. 20,38 m²)',
		'height'     => 'Stała: 1,22 m',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 7,0 × 7,0 m)',
		'weight'     => '~460 kg (8 modułów segmentowych)',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-octa.glb',
		'cad_pack'   => 'GF-CT-008_Panna-Octa_DWG-SKP-GLB.zip',
		'mount_info' => 'Kotwienie punktowe kołnierzy słupków do płyty żelbetowej C25/30 lub fundamentów punktowych.',
	),
	array(
		'id'         => 'panna-court',
		'code'       => 'GF-CT-003',
		'name'       => 'Panna Court',
		'shape'      => 'Prostokąt z narożnikami ściętymi 7,14 × 5,57 m (pow. 39,77 m²)',
		'height'     => 'Zmienna: 0,90 m – 1,22 m',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 9,2 × 7,6 m)',
		'weight'     => '~680 kg (konstrukcja modułowa skręcana)',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-court.glb',
		'cad_pack'   => 'GF-CT-003_Panna-Court_DWG-SKP-GLB.zip',
		'mount_info' => 'Kotwienie do płyty betonowej 12 cm z dylatacją obwodową; możliwość integracji paneli graficznych Art Panels GF-AP.',
	),
	array(
		'id'         => 'panna-cage-90',
		'code'       => 'GF-CT-005',
		'name'       => 'Panna Octa Cage 90',
		'shape'      => 'Ośmiokąt / Okrąg Ø ~6,00 m (pow. 28,27 m²)',
		'height'     => 'Stała: 0,90 m (pełna przezierność w osi wzroku)',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 8,0 × 8,0 m)',
		'weight'     => '~490 kg',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-octa.glb',
		'cad_pack'   => 'GF-CT-005_Cage-90_DWG-SKP.zip',
		'mount_info' => 'Kotwienie do płyty betonowej C25/30 lub podbudowy z kostki brukowej na ławie betonowej.',
	),
	array(
		'id'         => 'panna-cage-180',
		'code'       => 'GF-CT-006',
		'name'       => 'Panna Octa Cage 180',
		'shape'      => 'Ośmiokąt / Okrąg Ø ~6,00 m (pow. 28,27 m²)',
		'height'     => 'Stała: 1,80 m',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 8,0 × 8,0 m)',
		'weight'     => '~790 kg',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-octa.glb',
		'cad_pack'   => 'GF-CT-006_Cage-180_DWG-SKP.zip',
		'mount_info' => 'Wzmocnione kotwienie M12 do płyty żelbetowej C25/30 gr. min. 14 cm (obciążenie wiatrowe dla H=1,80 m).',
	),
	array(
		'id'         => 'panna-grid',
		'code'       => 'GF-CT-007',
		'name'       => 'Panna Grid',
		'shape'      => 'Prostokąt 6,21 × 4,65 m (pow. 28,88 m²)',
		'height'     => 'Stała: 1,10 m',
		'zone'       => 'Min. strefa bezp. 1,0 m wokół obrysu (plac min. 8,5 × 6,8 m)',
		'weight'     => '~560 kg',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-court.glb',
		'cad_pack'   => 'GF-CT-007_Panna-Grid_DWG-SKP.zip',
		'mount_info' => 'Kotwienie do płyty betonowej lub nawierzchni akrylowej Hard Court na betonie.',
	),
	array(
		'id'         => 'street-arena-15',
		'code'       => 'GF-CT-004',
		'name'       => 'Street Arena 15 (3 na 3)',
		'shape'      => 'Prostokąt 15,00 × 10,00 m (pow. 150,00 m²)',
		'height'     => '1,10 m (bandy boczne) / 2,00 m (strefy za bramkami)',
		'zone'       => 'Min. strefa bezp. 1,0–1,5 m wokół obrysu (plac min. 17,0 × 12,0 m)',
		'weight'     => '~1 650 kg (system modułowy)',
		'glb_url'    => get_template_directory_uri() . '/assets/js/home/hero-r3/panna-court.glb',
		'cad_pack'   => 'GF-CT-004_Street-Arena-15_DWG-SKP.zip',
		'mount_info' => 'Kotwienie do płyty żelbetowej C25/30 gr. min. 14–15 cm ze spadkiem 0,5–0,8% dla odwodnienia powierzchniowego.',
	),
);

$json_arch_models = wp_json_encode( $arch_models, JSON_UNESCAPED_UNICODE );
?>

<style>
/* Izolowane style podstrony Strefa dla Architektów — spójne z gft.css i Studio Damiana Gawrycha */
.gf-arch-page {
	background-color: #F7F7F5;
	color: #141413;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
	padding-bottom: 96px;
}
.gf-arch-container {
	max-width: 1280px;
	margin: 0 auto;
	padding: 0 24px;
}
.gf-arch-eyebrow {
	display: inline-flex;
	align-items: center;
	gap: 8px;
	font-size: 12px;
	font-weight: 600;
	letter-spacing: 0.06em;
	text-transform: uppercase;
	color: #6B6B66;
	margin-bottom: 14px;
}
.gf-arch-dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: #E53935;
}
.gf-arch-hero {
	padding: 56px 0 40px;
	border-bottom: 1px solid #E2E2DE;
}
.gf-arch-hero-grid {
	display: grid;
	grid-template-columns: 1.35fr 0.65fr;
	gap: 32px;
	align-items: end;
}
.gf-arch-title {
	font-size: clamp(32px, 4.4vw, 54px);
	line-height: 1.06;
	font-weight: 600;
	letter-spacing: -0.03em;
	margin: 0 0 18px;
}
.gf-arch-lead {
	font-size: 17px;
	line-height: 1.55;
	color: #4A4A46;
	max-width: 650px;
	margin: 0;
}
.gf-arch-hero-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px 24px;
}
.gf-arch-hero-card-label {
	font-size: 12px;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #6B6B66;
	margin-bottom: 6px;
}
.gf-arch-hero-card-val {
	font-size: 22px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin-bottom: 8px;
}
.gf-arch-hero-card-sub {
	font-size: 13px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0 0 14px;
}

/* Sekcja 1: Biblioteka CAD / BIM / 3D GLB */
.gf-arch-section {
	margin-top: 48px;
}
.gf-arch-sec-head {
	display: flex;
	justify-content: space-between;
	align-items: flex-end;
	flex-wrap: wrap;
	gap: 16px;
	margin-bottom: 24px;
}
.gf-arch-sec-title {
	font-size: 26px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin: 0 0 4px;
}
.gf-arch-sec-sub {
	font-size: 14px;
	color: #6B6B66;
	margin: 0;
}

.gf-arch-cad-grid {
	display: grid;
	grid-template-columns: repeat(4, 1fr);
	gap: 18px;
}
.gf-arch-cad-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 20px;
	display: flex;
	flex-direction: column;
	justify-content: space-between;
	transition: border-color 0.15s ease;
}
.gf-arch-cad-card:hover {
	border-color: #141413;
}
.gf-arch-cad-top {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 10px;
}
.gf-arch-code {
	font-size: 11.5px;
	font-weight: 600;
	color: #6B6B66;
	font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.gf-arch-formats {
	display: flex;
	gap: 4px;
}
.gf-arch-tag {
	font-size: 10.5px;
	font-weight: 600;
	background: #F2F2EE;
	color: #141413;
	padding: 2px 7px;
	border-radius: 5px;
}
.gf-arch-cad-name {
	font-size: 17px;
	font-weight: 600;
	margin: 0 0 6px;
}
.gf-arch-cad-dims {
	font-size: 12.5px;
	color: #5A5A55;
	line-height: 1.45;
	margin: 0 0 16px;
}
.gf-arch-cad-links {
	display: grid;
	grid-template-columns: 1fr 1fr;
	gap: 8px;
	padding-top: 12px;
	border-top: 1px solid #ECECE8;
}
.gf-arch-link-btn {
	display: inline-flex;
	align-items: center;
	justify-content: center;
	gap: 5px;
	padding: 8px 10px;
	border-radius: 8px;
	font-size: 12px;
	font-weight: 600;
	text-decoration: none;
	cursor: pointer;
	border: 1px solid #D8D8D2;
	background: #F7F7F5;
	color: #141413;
	transition: all 0.15s ease;
}
.gf-arch-link-btn:hover {
	background: #141413;
	color: #FFFFFF;
	border-color: #141413;
}
.gf-arch-link-btn.is-accent {
	background: #FFFFFF;
	border-color: #141413;
}

/* Sekcja 2: Generator OPZ (Opis Przedmiotu Zamówienia) */
.gf-arch-opz-wrap {
	display: grid;
	grid-template-columns: 1fr 1.2fr;
	gap: 28px;
	margin-top: 56px;
	padding-top: 48px;
	border-top: 1px solid #E2E2DE;
	align-items: start;
}
.gf-arch-panel {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	padding: 28px;
}
.gf-arch-field {
	margin-bottom: 18px;
}
.gf-arch-label {
	display: block;
	font-size: 13px;
	font-weight: 600;
	margin-bottom: 7px;
}
.gf-arch-select,
.gf-arch-input {
	width: 100%;
	background: #F7F7F5;
	border: 1px solid #D8D8D2;
	border-radius: 10px;
	padding: 11px 14px;
	font-size: 14px;
	color: #141413;
	font-family: inherit;
	box-sizing: border-box;
}
.gf-arch-checks {
	display: grid;
	gap: 8px;
}
.gf-arch-check {
	display: flex;
	align-items: flex-start;
	gap: 10px;
	padding: 10px 12px;
	background: #F7F7F5;
	border: 1px solid #E2E2DE;
	border-radius: 9px;
	font-size: 13px;
	cursor: pointer;
}
.gf-arch-check input {
	margin-top: 2px;
	accent-color: #E53935;
}

/* Arkusz OPZ */
.gf-arch-doc {
	background: #FAFAF8;
	border: 1px solid #DCDCD6;
	border-radius: 12px;
	padding: 24px;
	font-size: 13px;
	line-height: 1.6;
	color: #1E1E1C;
	background-image: linear-gradient(to right, rgba(0,0,0,0.025) 1px, transparent 1px),
	                  linear-gradient(to bottom, rgba(0,0,0,0.025) 1px, transparent 1px);
	background-size: 20px 20px;
	max-height: 640px;
	overflow-y: auto;
}
.gf-arch-doc pre {
	margin: 0;
	white-space: pre-wrap;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, sans-serif;
	font-size: 13px;
	line-height: 1.62;
	color: #1E1E1C;
}

/* Przyciski */
.gf-arch-actions {
	display: flex;
	flex-wrap: wrap;
	gap: 10px;
	margin-top: 18px;
}
.gf-arch-btn-primary {
	background: #E53935;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 12px 20px;
	font-size: 14px;
	font-weight: 600;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 8px;
}
.gf-arch-btn-primary:hover {
	background: #C62828;
	color: #FFFFFF;
}
.gf-arch-btn-dark {
	background: #141413;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 12px 20px;
	font-size: 14px;
	font-weight: 500;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 8px;
}
.gf-arch-btn-outline {
	background: #FFFFFF;
	color: #141413;
	border: 1px solid #D4D4CE;
	border-radius: 999px;
	padding: 11px 18px;
	font-size: 13.5px;
	font-weight: 500;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 6px;
}

/* Sekcja 3: Parametry wykonawcze dla projektu budowlanego */
.gf-arch-specs-grid {
	display: grid;
	grid-template-columns: repeat(3, 1fr);
	gap: 20px;
	margin-top: 48px;
	padding-top: 44px;
	border-top: 1px solid #E2E2DE;
}
.gf-arch-spec-box {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px;
}
.gf-arch-spec-box h3 {
	font-size: 16px;
	font-weight: 600;
	margin: 0 0 10px;
}
.gf-arch-spec-list {
	margin: 0;
	padding-left: 18px;
	font-size: 13.5px;
	line-height: 1.55;
	color: #4A4A46;
}
.gf-arch-spec-list li {
	margin-bottom: 6px;
}

@media (max-width: 1080px) {
	.gf-arch-cad-grid {
		grid-template-columns: repeat(2, 1fr);
	}
	.gf-arch-hero-grid,
	.gf-arch-opz-wrap {
		grid-template-columns: 1fr;
	}
}
@media (max-width: 640px) {
	.gf-arch-cad-grid,
	.gf-arch-specs-grid {
		grid-template-columns: 1fr;
	}
}
</style>

<main id="primary" class="gf-arch-page">
	<div class="gf-arch-container">

		<!-- HERO -->
		<section class="gf-arch-hero">
			<div class="gf-arch-hero-grid">
				<div>
					<div class="gf-arch-eyebrow">
						<span class="gf-arch-dot"></span>
						B2B · Architekci krajobrazu · Urbaniści · Biura projektowe
					</div>
					<h1 class="gf-arch-title">Materiały dla architektów i projektantów.</h1>
					<p class="gf-arch-lead">
						Projektujemy konstrukcję, nawierzchnię i grafikę jako jeden spójny przedmiot architektoniczny. Pobierz modele 3D (.GLB), rzuty do projektu zagospodarowania terenu (PZT) oraz wygeneruj techniczny Opis Przedmiotu Zamówienia (OPZ) zgodny z Prawem Zamówień Publicznych.
					</p>
				</div>
				<div class="gf-arch-hero-card">
					<div class="gf-arch-hero-card-label">Wsparcie autorskie studia</div>
					<div class="gf-arch-hero-card-val">Konsultacja z projektantem</div>
					<p class="gf-arch-hero-card-sub">
						Potrzebujesz niestandardowej palety RAL, wkomponowania wzoru nawierzchni w PZT lub dedykowanych plików DWG pod konkretny rzut? Skontaktuj się bezpośrednio z Damianem Gawrychem.
					</p>
					<a href="<?php echo esc_url( home_url( '/gamefields-lab/' ) ); ?>" class="gf-arch-btn-dark" style="width:100%; justify-content:center;">
						Otwórz Gamefields Lab 3D ↗
					</a>
				</div>
			</div>
		</section>

		<!-- SEKCJA 1: KARTY MODELI Z PLIKAMI 3D GLB I ZAMÓWIENIEM DWG -->
		<section class="gf-arch-section">
			<div class="gf-arch-sec-head">
				<div>
					<h2 class="gf-arch-sec-title">1. Biblioteka modeli technicznych i plików 3D</h2>
					<p class="gf-arch-sec-sub">Wizualizacje koncepcyjne. Wymiary, materiały i dokumentację techniczną potwierdzamy indywidualnie przed wykorzystaniem w projekcie.</p>
				</div>
			</div>

			<div class="gf-arch-cad-grid">
				<?php foreach ( $arch_models as $m ) : ?>
					<article class="gf-arch-cad-card">
						<div>
							<div class="gf-arch-cad-top">
								<span class="gf-arch-code"><?php echo esc_html( $m['code'] ); ?></span>
								<div class="gf-arch-formats">
									<span class="gf-arch-tag">DWG</span>
									<span class="gf-arch-tag">SKP</span>
									<span class="gf-arch-tag">GLB</span>
								</div>
							</div>
							<h3 class="gf-arch-cad-name"><?php echo esc_html( $m['name'] ); ?></h3>
							<p class="gf-arch-cad-dims">
								<strong>Obrys:</strong> <?php echo esc_html( $m['shape'] ); ?><br>
								<strong>Wysokość:</strong> <?php echo esc_html( $m['height'] ); ?>
							</p>
						</div>

						<div class="gf-arch-cad-links">
							<a href="<?php echo esc_url( home_url( '/kontakt/' ) ); ?>" class="gf-arch-link-btn is-accent">Zapytaj o model i dokumentację</a>
							<button type="button" class="gf-arch-link-btn gf-select-for-opz" data-model-id="<?php echo esc_attr( $m['id'] ); ?>">
								Generuj OPZ ↓
							</button>
						</div>
					</article>
				<?php endforeach; ?>
			</div>
		</section>

		<!-- SEKCJA 2: GENERATOR OPZ (OPIS PRZEDMIOTU ZAMÓWIENIA) -->
		<section class="gf-arch-opz-wrap" id="generator-opz">
			<div class="gf-arch-panel">
				<h2 class="gf-arch-sec-title" style="font-size:21px; margin-bottom:6px;">2. Konfigurator Opisu Przedmiotu Zamówienia (OPZ)</h2>
				<p class="gf-arch-sec-sub" style="margin-bottom:20px;">
					Wygeneruj neutralny, równoważny opis techniczny do specyfikacji przetargowej (SWZ) lub projektu wykonawczego.
				</p>

				<div class="gf-arch-field">
					<label class="gf-arch-label" for="opz-model">System / model referencyjny</label>
					<select id="opz-model" class="gf-arch-select">
						<?php foreach ( $arch_models as $idx => $m ) : ?>
							<option value="<?php echo esc_attr( $m['id'] ); ?>" <?php selected( $idx, 0 ); ?>>
								<?php echo esc_html( $m['code'] . ' · ' . $m['name'] ); ?>
							</option>
						<?php endforeach; ?>
					</select>
				</div>

				<div class="gf-arch-field">
					<label class="gf-arch-label" for="opz-surface">System podbudowy i nawierzchni</label>
					<select id="opz-surface" class="gf-arch-select">
						<option value="acrylic_pattern" selected>Płyta betonowa C25/30 (12 cm) + nawierzchnia akrylowa malowana we wzór wielobarwny (3–5 kolorów)</option>
						<option value="acrylic_mono">Płyta betonowa C25/30 (12 cm) + wielowarstwowa nawierzchnia akrylowa Hard Court (kolor jednolity)</option>
						<option value="epdm">Płyta betonowa C25/30 (12 cm) + nawierzchnia poliuretanowa EPDM wylewana (PN-EN 14877)</option>
						<option value="turf">Płyta betonowa C25/30 (12 cm) + sztuczna trawa sportowa zasypowa</option>
						<option value="existing">Kotwienie bezpośrednio do istniejącej, nośnej płyty betonowej / asfaltowej inwestora</option>
					</select>
				</div>

				<div class="gf-arch-field">
					<label class="gf-arch-label" for="opz-ral">Kolorystyka konstrukcji stalowej (paleta RAL)</label>
					<input type="text" id="opz-ral" class="gf-arch-input" value="RAL 7016 (Antracyt / Grafit strukturalny) + akcent RAL 3020 (Czerwień sygnałowa)">
				</div>

				<div class="gf-arch-field">
					<label class="gf-arch-label">Wymagania dodatkowe w specyfikacji</label>
					<div class="gf-arch-checks">
						<label class="gf-arch-check">
							<input type="checkbox" id="opz-chk-zinc" checked>
							<span>Zabezpieczenie antykorozyjne: cynkowanie ogniowe wg PN-EN ISO 1461 + lakierowanie proszkowe</span>
						</label>
						<label class="gf-arch-check">
							<input type="checkbox" id="opz-chk-noiseless" checked>
							<span>Tłumienie drgań i hałasu: przekładki elastomerowe na stykach paneli oraz sztywne mocowanie eliminujące brzęczenie</span>
						</label>
						<label class="gf-arch-check">
							<input type="checkbox" id="opz-chk-nylonless" checked>
							<span>Bramki ze zintegrowanym wypełnieniem stalowym (całkowity brak siatek sznurkowych)</span>
						</label>
						<label class="gf-arch-check">
							<input type="checkbox" id="opz-chk-equiv" checked>
							<span>Klauzula równoważności zgodna z art. 99 ust. 5 ustawy PZP</span>
						</label>
					</div>
				</div>
			</div>

			<div class="gf-arch-panel">
				<div style="display:flex; justify-content:space-between; align-items:center; gap:12px; margin-bottom:16px;">
					<div>
						<h2 class="gf-arch-sec-title" style="font-size:21px; margin:0;">Gotowy fragment OPZ do dokumentacji</h2>
					</div>
				</div>

				<div class="gf-arch-doc">
					<pre id="opz-output"></pre>
				</div>

				<div class="gf-arch-actions">
					<button type="button" class="gf-arch-btn-primary" id="opz-copy-btn">
						Kopiuj tekst OPZ do dokumentacji
					</button>
					<a href="<?php echo esc_url( home_url( '/#kontakt' ) ); ?>" class="gf-arch-btn-outline">
						Zamów pełną paczkę DWG/SKP na e-mail →
					</a>
				</div>
			</div>
		</section>

		<!-- SEKCJA 3: WYTYCZNE PROJEKTOWE DO PZT -->
		<section class="gf-arch-specs-grid">
			<div class="gf-arch-spec-box">
				<h3>Wytyczne do PZT i posadowienia</h3>
				<ul class="gf-arch-spec-list">
					<li><strong>Strefa bezpieczeństwa:</strong> min. 1,0 m wolnej przestrzeni wokół zewnętrznego obrysu band (bez stałych przeszkód).</li>
					<li><strong>Podbudowa standardowa:</strong> warstwa odsączająca z piasku, podbudowa z kruszywa łamanego 15–20 cm oraz płyta betonowa C25/30 gr. 12–14 cm ze spadkiem 0,5–0,8%.</li>
					<li><strong>Formalności:</strong> areny o powierzchni zabudowy do 35 m² kwalifikują się jako obiekty małej architektury / urządzenia sportowe.</li>
				</ul>
			</div>
			<div class="gf-arch-spec-box">
				<h3>Wymagania dla wzorów malowanych</h3>
				<ul class="gf-arch-spec-list">
					<li><strong>Każdy wzór Gamefields</strong> jest zoptymalizowany pod wykonawstwo na budowie: minimalna szerokość pasa barwnego wynosi 20 cm.</li>
					<li><strong>Paleta farb:</strong> 3 do 5 kolorów z bazy farb sportowych poliuretanowo-akrylowych o wysokiej odporności na ścieranie i UV.</li>
					<li><strong>Czytelność gry:</strong> linie dyscypliny (koszykówka 3×3, pickleball, siatkówka, piłka) zachowują pełen kontrast względem wzoru tła.</li>
				</ul>
			</div>
			<div class="gf-arch-spec-box">
				<h3>Akustyka i otoczenie mieszkaniowe</h3>
				<ul class="gf-arch-spec-list">
					<li><strong>Sztywna konstrukcja modułowa:</strong> brak luźnych przęseł ogrodzeniowych eliminuje metaliczny pogłos typowy dla standardowych klatek piłkarskich.</li>
					<li><strong>Warianty ciche:</strong> dla lokalizacji w dziedzińcach mieszkaniowych rekomendujemy nawierzchnie EPDM (PN-EN 14877) lub sztuczną trawę.</li>
					<li><strong>Dostępność:</strong> wejścia o szerokości umożliwiającej swobodny wjazd wózkiem inwalidzkim oraz sprzętem utrzymaniowym.</li>
				</ul>
			</div>
		</section>

	</div>
</main>

<script>
(function() {
	const models = <?php echo $json_arch_models; ?>;
	const modelMap = {};
	models.forEach(m => { modelMap[m.id] = m; });

	const elModel = document.getElementById('opz-model');
	const elSurface = document.getElementById('opz-surface');
	const elRal = document.getElementById('opz-ral');
	const chkZinc = document.getElementById('opz-chk-zinc');
	const chkNoiseless = document.getElementById('opz-chk-noiseless');
	const chkNylonless = document.getElementById('opz-chk-nylonless');
	const chkEquiv = document.getElementById('opz-chk-equiv');
	const outputEl = document.getElementById('opz-output');

	const surfaceSpecs = {
		acrylic_pattern: 'Wykonanie podbudowy z kruszywa łamanego stabilizowanego mechanicznie oraz płyty betonowej klasy min. C25/30 o grubości 12 cm z dylatacjami i spadkiem poprzecznym 0,5–0,8%. Nawierzchnia sportowa wykończona systemem powłok akrylowo-poliuretanowych malowanych we wielobarwny wzór geometryczny (3–5 kolorów, szerokość pasów min. 20 cm) z zachowaniem pełnej czytelności linii gry.',
		acrylic_mono: 'Wykonanie podbudowy z kruszywa łamanego oraz płyty betonowej klasy min. C25/30 o grubości 12 cm. Wielowarstwowa nawierzchnia sportowa typu Hard Court na bazie żywic akrylowych (min. 4 warstwy: podkład szpachlowy, warstwa wyrównująca, dwie warstwy nawierzchniowe antypoślizgowe) wraz z malowaniem linii gry.',
		epdm: 'Wykonanie płyty betonowej C25/30 gr. 12 cm oraz bezspoinowej, przepuszczalnej dla wody nawierzchni poliuretanowej typu EPDM wylewanej na miejscu (warstwa podkładowa SBR + warstwa użytkowa z kolorowego granulatu EPDM), zgodnej z normą PN-EN 14877.',
		turf: 'Wykonanie płyty betonowej C25/30 gr. 12 cm ze spadkiem odwadniającym oraz montaż nawierzchni ze sztucznej trawy sportowej (włókno monofilowe polietylenowe, wysokość runa 15–20 mm, zasyp piaskiem kwarcowym) wraz z wklejonymi liniami gry.',
		existing: 'Montaż konstrukcji bezpośrednio na istniejącym, utwardzonym podłożu betonowym lub asfaltowym inwestora po uprzednim oczyszczeniu i weryfikacji nośności płyty.'
	};

	function renderOPZ() {
		const m = modelMap[elModel.value] || models[0];
		const ral = elRal.value.trim() || 'RAL 7016';

		let lines = [];
		lines.push('OPIS PRZEDMIOTU ZAMÓWIENIA — MODUŁOWA ARENA SPORTOWA (TYP: ' + m.name.toUpperCase() + ' / ' + m.code + ')');
		lines.push('');
		lines.push('1. PARAMETRY GEOMETRYCZNE I KONSTRUKCYJNE');
		lines.push('• Kształt i wymiary zewnętrzne: ' + m.shape + '.');
		lines.push('• Wysokość band obwodowych: ' + m.height + '.');
		lines.push('• Strefa bezpieczeństwa: ' + m.zone + '.');
		lines.push('• Masa całkowita konstrukcji: ' + m.weight + '.');
		lines.push('• Konstrukcja nośna wykonana z profili stalowych zamkniętych (gatunek stali min. S235JR) łączonych systemowo za pomocą połączeń śrubowych ze stali nierdzewnej klasy A2, bez widocznych ostrych krawędzi i wystających śrub od strony pola gry.');
		lines.push('');
		lines.push('2. ZABEZPIECZENIE ANTYKOROZYJNE I KOLORYSTYKA');
		if (chkZinc.checked) {
			lines.push('• Wszystkie elementy stalowe zabezpieczone antykorozyjnie poprzez cynkowanie ogniowe zanurzeniowe zgodnie z normą PN-EN ISO 1461, a następnie lakierowane proszkowo farbami poliestrowymi odpornymi na promieniowanie UV.');
		} else {
			lines.push('• Elementy stalowe zabezpieczone podkładem cynkowym oraz lakierowane proszkowo farbami poliestrowymi odpornymi na promieniowanie UV.');
		}
		lines.push('• Kolorystyka konstrukcji i paneli: ' + ral + '.');
		lines.push('');
		lines.push('3. WYPOSAŻENIE, BEZPIECZEŃSTWO I AKUSTYKA');
		if (chkNylonless.checked) {
			lines.push('• Dwie zintegrowane bramki do gry w piłkę nożną uliczną (panna / street football) ze stałym wypełnieniem z profili/prętów stalowych — wyklucza się stosowanie siatek sznurkowych lub polipropylenowych podatnych na przecięcia i wandalizm.');
		}
		if (chkNoiseless.checked) {
			lines.push('• Połączenia między modułami band wyposażone w przekładki tłumiące drgania oraz sztywne ryglowanie ograniczające drgania przy uderzeniu piłki.');
		}
		lines.push('• Wejście do areny zaprojektowane w sposób umożliwiający swobodny dostęp osobom z niepełnosprawnościami (szerokość przejścia dostosowana do wózka inwalidzkiego) oraz wjazd lekkiego sprzętu utrzymaniowego.');
		lines.push('');
		lines.push('4. POSADOWIENIE I NAWIERZCHNIA SPORTOWA');
		lines.push('• Sposób montażu: ' + m.mount_info);
		lines.push('• Nawierzchnia: ' + surfaceSpecs[elSurface.value]);
		lines.push('');
		lines.push('5. DOKUMENTACJA ODBIOROWA I GWARANCJA');
		lines.push('• Wykonawca dostarczy wraz z obiektem instrukcję użytkowania i konserwacji, kartę techniczną wyrobu oraz deklarację zgodności z właściwymi normami bezpieczeństwa dla urządzeń sportowych (PN-EN 15312 / PN-EN 1176 w zakresie braku zakleszczeń).');
		lines.push('• Wymagana gwarancja na konstrukcję stalową i powłokę antykorozyjną: zgodnie z indywidualną ofertą.');

		if (chkEquiv.checked) {
			lines.push('');
			lines.push('6. KLAUZULA RÓWNOWAŻNOŚCI (ART. 99 UST. 5 USTAWY PZP)');
			lines.push('• Wskazane powyżej parametry określają minimalne standardy techniczne, estetyczne i użytkowe. Zamawiający dopuszcza rozwiązania równoważne pod warunkiem zachowania zbliżonej geometrii, pełnej sztywności paneli bez siatek sznurkowych, zabezpieczenia antykorozyjnego oraz spójności architektonicznej z projektem zagospodarowania terenu.');
		}

		outputEl.textContent = lines.join('\n');
	}

	[elModel, elSurface, elRal, chkZinc, chkNoiseless, chkNylonless, chkEquiv].forEach(el => {
		el.addEventListener('input', renderOPZ);
		el.addEventListener('change', renderOPZ);
	});

	document.querySelectorAll('.gf-select-for-opz').forEach(btn => {
		btn.addEventListener('click', function() {
			elModel.value = this.dataset.modelId;
			renderOPZ();
			document.getElementById('generator-opz').scrollIntoView({ behavior: 'smooth' });
		});
	});

	document.getElementById('opz-copy-btn').addEventListener('click', function() {
		navigator.clipboard.writeText(outputEl.textContent).then(() => {
			const orig = this.textContent;
			this.textContent = 'Skopiowano OPZ do schowka ✓';
			setTimeout(() => { this.textContent = orig; }, 2200);
		});
	});

	renderOPZ();
})();
</script>

<?php
get_footer();
