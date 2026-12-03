<?php
/**
 * Template Name: Renowacja Starego Placu (Gamefields)
 * Template Post Type: page
 *
 * Szablon kalkulatora renowacji istniejących boisk asfaltowych / betonowych ("Stary Plac -> Nowe Boisko")
 * dla motywu gamefields (v1.0.45+).
 * Lokalizacja w motywie: gamefields/templates/page-renowacja-placu.php
 * Wykorzystuje natywne style (gft.css / gft-standard.css) oraz dane z data/studio-shop.json.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

get_header();

// Odczyt bazy z pliku data/studio-shop.json w motywie
$shop_json_path = get_template_directory() . '/data/studio-shop.json';
$raw_shop_data  = array();
if ( file_exists( $shop_json_path ) ) {
	$decoded = json_decode( file_get_contents( $shop_json_path ), true );
	if ( is_array( $decoded ) ) {
		$raw_shop_data = $decoded;
	}
}

// Presety wymiarów typowych boisk szkolnych, osiedlowych i miejskich
$court_presets = array(
	array(
		'id'       => 'custom',
		'name'     => 'Własne wymiary placu',
		'len'      => 20.0,
		'wid'      => 12.0,
		'sport'    => 'Plac wielofunkcyjny / strefa gier',
		'days'     => '3–4 dni robocze',
	),
	array(
		'id'       => 'basket-3x3',
		'name'     => 'Koszykówka 3×3 (strefa 18 × 14 m)',
		'len'      => 18.0,
		'wid'      => 14.0,
		'sport'    => 'Koszykówka 3×3 (pole 15 × 11 m + strefa)',
		'days'     => '3–4 dni robocze',
	),
	array(
		'id'       => 'pickleball',
		'name'     => 'Pickleball (18,3 × 9,1 m)',
		'len'      => 18.3,
		'wid'      => 9.1,
		'sport'    => 'Pickleball (pole 13,41 × 6,10 m + wybieg)',
		'days'     => '2–3 dni robocze',
	),
	array(
		'id'       => 'street-15',
		'name'     => 'Piłka 3×3 / Street Football (15 × 10 m)',
		'len'      => 15.0,
		'wid'      => 10.0,
		'sport'    => 'Street Football 3×3 (pole 15 × 10 m)',
		'days'     => '2–3 dni robocze',
	),
	array(
		'id'       => 'volleyball',
		'name'     => 'Siatkówka / Badmington (24 × 15 m)',
		'len'      => 24.0,
		'wid'      => 15.0,
		'sport'    => 'Siatkówka (pole 18 × 9 m + wybieg)',
		'days'     => '4–5 dni roboczych',
	),
	array(
		'id'       => 'basket-full',
		'name'     => 'Pełna Koszykówka szkolna (32 × 19 m)',
		'len'      => 32.0,
		'wid'      => 19.0,
		'sport'    => 'Koszykówka pełnowymiarowa (28 × 15 m)',
		'days'     => '5–7 dni roboczych',
	),
);

$json_presets = wp_json_encode( $court_presets, JSON_UNESCAPED_UNICODE );
?>

<style>
/* Izolowane style podstrony Renowacja Placu — spójne z gft.css i Studio Damiana Gawrycha */
.gf-ren-page {
	background-color: #F7F7F5;
	color: #141413;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
	padding-bottom: 96px;
}
.gf-ren-container {
	max-width: 1280px;
	margin: 0 auto;
	padding: 0 24px;
}
.gf-ren-eyebrow {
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
.gf-ren-dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: #E53935;
}
.gf-ren-hero {
	padding: 56px 0 40px;
	border-bottom: 1px solid #E2E2DE;
}
.gf-ren-hero-grid {
	display: grid;
	grid-template-columns: 1.35fr 0.65fr;
	gap: 32px;
	align-items: end;
}
.gf-ren-title {
	font-size: clamp(32px, 4.4vw, 54px);
	line-height: 1.06;
	font-weight: 600;
	letter-spacing: -0.03em;
	margin: 0 0 18px;
}
.gf-ren-lead {
	font-size: 17px;
	line-height: 1.55;
	color: #4A4A46;
	max-width: 650px;
	margin: 0;
}
.gf-ren-hero-badge {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px 24px;
}
.gf-ren-hero-badge-label {
	font-size: 12px;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #6B6B66;
	margin-bottom: 6px;
}
.gf-ren-hero-badge-val {
	font-size: 26px;
	font-weight: 600;
	letter-spacing: -0.02em;
	color: #141413;
	margin-bottom: 6px;
}
.gf-ren-hero-badge-sub {
	font-size: 13px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0;
}

/* Główny układ: Konfigurator + Podgląd oszczędności */
.gf-ren-grid {
	display: grid;
	grid-template-columns: 1fr 1.1fr;
	gap: 28px;
	margin-top: 36px;
	align-items: start;
}
.gf-ren-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	padding: 28px;
}
.gf-ren-card-head {
	padding-bottom: 18px;
	margin-bottom: 22px;
	border-bottom: 1px solid #ECECE8;
}
.gf-ren-card-title {
	font-size: 21px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin: 0 0 4px;
}
.gf-ren-card-sub {
	font-size: 13.5px;
	color: #6B6B66;
	margin: 0;
}

/* Kontrolki */
.gf-ren-field {
	margin-bottom: 18px;
}
.gf-ren-label {
	display: flex;
	justify-content: space-between;
	align-items: center;
	font-size: 13px;
	font-weight: 600;
	margin-bottom: 7px;
}
.gf-ren-label span {
	font-weight: 400;
	color: #6B6B66;
	font-size: 12px;
}
.gf-ren-input,
.gf-ren-select {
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
.gf-ren-input:focus,
.gf-ren-select:focus {
	outline: none;
	border-color: #141413;
	background: #FFFFFF;
}
.gf-ren-row-2 {
	display: grid;
	grid-template-columns: 1fr 1fr;
	gap: 14px;
}

/* Karty wyboru systemu i wzoru */
.gf-ren-options {
	display: grid;
	gap: 8px;
}
.gf-ren-opt {
	display: flex;
	justify-content: space-between;
	align-items: flex-start;
	gap: 12px;
	padding: 12px 14px;
	background: #F7F7F5;
	border: 1px solid #E2E2DE;
	border-radius: 10px;
	cursor: pointer;
	transition: all 0.15s ease;
}
.gf-ren-opt.is-active {
	background: #FFFFFF;
	border-color: #141413;
	box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.gf-ren-opt-left {
	display: flex;
	align-items: flex-start;
	gap: 10px;
}
.gf-ren-opt input {
	margin-top: 3px;
	accent-color: #E53935;
}
.gf-ren-opt-title {
	font-size: 13.5px;
	font-weight: 600;
	display: block;
}
.gf-ren-opt-desc {
	font-size: 12px;
	color: #6B6B66;
	display: block;
	margin-top: 2px;
}
.gf-ren-opt-rate {
	font-size: 12.5px;
	font-weight: 600;
	color: #141413;
	white-space: nowrap;
}

/* Wizualizacja porównania: Budowa od zera vs Renowacja */
.gf-ren-compare-box {
	background: #FAFAF8;
	border: 1px solid #DCDCD6;
	border-radius: 14px;
	padding: 22px;
	margin-bottom: 20px;
	background-image: linear-gradient(to right, rgba(0,0,0,0.025) 1px, transparent 1px),
	                  linear-gradient(to bottom, rgba(0,0,0,0.025) 1px, transparent 1px);
	background-size: 20px 20px;
}
.gf-ren-bars {
	display: grid;
	gap: 16px;
}
.gf-ren-bar-item {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 11px;
	padding: 14px 16px;
}
.gf-ren-bar-item.is-highlight {
	border-color: #141413;
	border-width: 1.5px;
}
.gf-ren-bar-top {
	display: flex;
	justify-content: space-between;
	align-items: baseline;
	gap: 10px;
	margin-bottom: 8px;
}
.gf-ren-bar-name {
	font-size: 13.5px;
	font-weight: 600;
}
.gf-ren-bar-val {
	font-size: 17px;
	font-weight: 600;
}
.gf-ren-bar-track {
	height: 10px;
	background: #ECECE8;
	border-radius: 999px;
	overflow: hidden;
	margin-bottom: 6px;
}
.gf-ren-bar-fill-old {
	height: 100%;
	background: #9E9E98;
	border-radius: 999px;
	width: 100%;
}
.gf-ren-bar-fill-new {
	height: 100%;
	background: #E53935;
	border-radius: 999px;
	transition: width 0.25s ease;
}
.gf-ren-bar-note {
	font-size: 12px;
	color: #6B6B66;
}

/* Czarny baner oszczędności */
.gf-ren-savings-banner {
	background: #141413;
	color: #FFFFFF;
	border-radius: 14px;
	padding: 22px 24px;
}
.gf-ren-savings-top {
	display: flex;
	justify-content: space-between;
	align-items: center;
	gap: 16px;
	margin-bottom: 12px;
}
.gf-ren-savings-tag {
	display: inline-block;
	background: #E53935;
	color: #FFFFFF;
	font-size: 11.5px;
	font-weight: 600;
	padding: 4px 10px;
	border-radius: 999px;
}
.gf-ren-savings-amount {
	font-size: 32px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin: 4px 0;
}
.gf-ren-savings-sub {
	font-size: 13px;
	color: #B8B8B2;
	margin: 0 0 16px;
}
.gf-ren-meta-grid {
	display: grid;
	grid-template-columns: repeat(3, 1fr);
	gap: 12px;
	padding-top: 14px;
	border-top: 1px solid rgba(255,255,255,0.14);
	font-size: 12.5px;
	color: #D4D4CE;
}
.gf-ren-meta-grid strong {
	display: block;
	font-size: 14.5px;
	color: #FFFFFF;
	margin-top: 2px;
}

/* Przełącznik Netto / Brutto */
.gf-ren-vat-toggle {
	display: inline-flex;
	background: #ECECE8;
	border-radius: 999px;
	padding: 3px;
}
.gf-ren-vat-btn {
	border: none;
	background: transparent;
	padding: 6px 14px;
	border-radius: 999px;
	font-size: 12.5px;
	font-weight: 600;
	color: #5A5A55;
	cursor: pointer;
}
.gf-ren-vat-btn.is-active {
	background: #FFFFFF;
	color: #141413;
	box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}

/* Przyciski */
.gf-ren-actions {
	display: flex;
	flex-wrap: wrap;
	gap: 10px;
	margin-top: 20px;
}
.gf-ren-btn-primary {
	background: #E53935;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 13px 22px;
	font-size: 14px;
	font-weight: 600;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 8px;
}
.gf-ren-btn-primary:hover {
	background: #C62828;
	color: #FFFFFF;
}
.gf-ren-btn-secondary {
	background: #FFFFFF;
	color: #141413;
	border: 1px solid #D4D4CE;
	border-radius: 999px;
	padding: 12px 20px;
	font-size: 13.5px;
	font-weight: 500;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 6px;
}
.gf-ren-btn-secondary:hover {
	border-color: #141413;
}

/* 4 etapy renowacji bez ciężkiego sprzętu */
.gf-ren-steps {
	margin-top: 56px;
	padding-top: 44px;
	border-top: 1px solid #E2E2DE;
}
.gf-ren-steps-grid {
	display: grid;
	grid-template-columns: repeat(4, 1fr);
	gap: 18px;
	margin-top: 24px;
}
.gf-ren-step {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 20px;
}
.gf-ren-step-num {
	font-size: 12px;
	font-weight: 600;
	color: #E53935;
	margin-bottom: 8px;
}
.gf-ren-step h3 {
	font-size: 16px;
	font-weight: 600;
	margin: 0 0 6px;
}
.gf-ren-step p {
	font-size: 13.5px;
	line-height: 1.48;
	color: #5A5A55;
	margin: 0;
}

@media (max-width: 980px) {
	.gf-ren-hero-grid,
	.gf-ren-grid {
		grid-template-columns: 1fr;
	}
	.gf-ren-steps-grid {
		grid-template-columns: repeat(2, 1fr);
	}
}
@media (max-width: 600px) {
	.gf-ren-row-2,
	.gf-ren-meta-grid,
	.gf-ren-steps-grid {
		grid-template-columns: 1fr;
	}
}
</style>

<main id="primary" class="gf-ren-page">
	<div class="gf-ren-container">

		<!-- HERO -->
		<section class="gf-ren-hero">
			<div class="gf-ren-hero-grid">
				<div>
					<div class="gf-ren-eyebrow">
						<span class="gf-ren-dot"></span>
						Szkoły · Spółdzielnie · Gminy · Orliki
					</div>
					<h1 class="gf-ren-title">Stary plac asfaltowy → Nowe boisko we wzorze Gamefields.</h1>
					<p class="gf-ren-lead">
						Nie musisz rozkuwać istniejącego asfaltu ani wylewać nowej płyty betonowej za kilkaset tysięcy złotych. Jeśli podbudowa trzyma poziom, szlifujemy, naprawiamy spękania i malujemy boisko w autorski wzór z liniami gry w 3–5 dni.
					</p>
				</div>
				<div class="gf-ren-hero-badge">
					<div class="gf-ren-hero-badge-label">Oszczędność względem nowej budowy</div>
					<div class="gf-ren-hero-badge-val">Do 55–65% taniej</div>
					<p class="gf-ren-hero-badge-sub">
						Zakres prac i formalności zależą od stanu placu oraz lokalizacji. Stawki zgodne z cennikiem nawierzchni Gamefields (od 78 zł/m² netto).
					</p>
				</div>
			</div>
		</section>

		<!-- KALKULATOR RENOWACJI -->
		<section class="gf-ren-grid">

			<!-- LEWA KOLUMNA: DANE STAREGO PLACU -->
			<div class="gf-ren-card">
				<div class="gf-ren-card-head" style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
					<div>
						<h2 class="gf-ren-card-title">1. Wymiary i stan obecnego placu</h2>
						<p class="gf-ren-card-sub">Wybierz gotowy format boiska lub wpisz metraż swojego asfaltu/betonu.</p>
					</div>
					<div class="gf-ren-vat-toggle" role="group" aria-label="Przełącznik VAT">
						<button type="button" class="gf-ren-vat-btn is-active" data-vat="net">Netto</button>
						<button type="button" class="gf-ren-vat-btn" data-vat="gross">Brutto</button>
					</div>
				</div>

				<div class="gf-ren-field">
					<label class="gf-ren-label" for="ren-preset">Format docelowego boiska</label>
					<select id="ren-preset" class="gf-ren-select">
						<?php foreach ( $court_presets as $idx => $p ) : ?>
							<option value="<?php echo esc_attr( $p['id'] ); ?>" <?php selected( $idx, 1 ); ?>>
								<?php echo esc_html( $p['name'] ); ?>
							</option>
						<?php endforeach; ?>
					</select>
				</div>

				<div class="gf-ren-row-2">
					<div class="gf-ren-field">
						<label class="gf-ren-label" for="ren-len">Długość placu (m)</label>
						<input type="number" id="ren-len" class="gf-ren-input" value="18" min="4" max="60" step="0.5">
					</div>
					<div class="gf-ren-field">
						<label class="gf-ren-label" for="ren-wid">Szerokość placu (m)</label>
						<input type="number" id="ren-wid" class="gf-ren-input" value="14" min="4" max="40" step="0.5">
					</div>
				</div>

				<div class="gf-ren-field">
					<label class="gf-ren-label">System nawierzchni i wariant graficzny</label>
					<div class="gf-ren-options" id="ren-system-options">
						<label class="gf-ren-opt">
							<div class="gf-ren-opt-left">
								<input type="radio" name="ren_system" value="paint_mono">
								<div>
									<span class="gf-ren-opt-title">Malowanie farbą sportową — jednolity kolor + linie</span>
									<span class="gf-ren-opt-desc">Odświeżenie istniejącego asfaltu/betonu powłoką poliuretanowo-akrylową.</span>
								</div>
							</div>
							<span class="gf-ren-opt-rate">78 zł/m²</span>
						</label>

						<label class="gf-ren-opt is-active">
							<div class="gf-ren-opt-left">
								<input type="radio" name="ren_system" value="paint_pattern" checked>
								<div>
									<span class="gf-ren-opt-title">Malowanie farbą sportową — Wzór Gamefields (3–5 kolorów)</span>
									<span class="gf-ren-opt-desc">Autorska grafika (Wycinanka, Pasiak, Murale, Masters) + czytelne linie gry.</span>
								</div>
							</div>
							<span class="gf-ren-opt-rate">135 zł/m²</span>
						</label>

						<label class="gf-ren-opt">
							<div class="gf-ren-opt-left">
								<input type="radio" name="ren_system" value="acrylic_pattern">
								<div>
									<span class="gf-ren-opt-title">Pełny system warstwowy Akryl Hard Court + Wzór Gamefields</span>
									<span class="gf-ren-opt-desc">Wielowarstwowa nawierzchnia turniejowa jak na kortach + grafika.</span>
								</div>
							</div>
							<span class="gf-ren-opt-rate">265 zł/m²</span>
						</label>
					</div>
				</div>

				<div class="gf-ren-field">
					<label class="gf-ren-label" for="ren-condition">Stan techniczny obecnej nawierzchni</label>
					<select id="ren-condition" class="gf-ren-select">
						<option value="good">Dobry — równy asfalt lub beton, wymaga tylko mycia ciśnieniowego i gruntowania (+0 zł/m²)</option>
						<option value="medium" selected>Średni — drobne pęknięcia i ubytki do szpachlowania masą naprawczą (+24 zł/m²)</option>
						<option value="worn">Zużyty — liczne spękania, łuszcząca się stara farba, szlifowanie + wyrównanie (+48 zł/m²)</option>
					</select>
				</div>

				<div class="gf-ren-field" style="margin-bottom:0;">
					<label class="gf-ren-opt" style="align-items:center;">
						<div class="gf-ren-opt-left" style="align-items:center;">
							<input type="checkbox" id="ren-add-arena">
							<div>
								<span class="gf-ren-opt-title">Dodaj na fragmencie placu arenę Panna Play (Ø 6 m)</span>
								<span class="gf-ren-opt-desc">Połączenie pełnego boiska z zamkniętą areną 1 na 1 zakotwioną do płyty.</span>
							</div>
						</div>
						<span class="gf-ren-opt-rate" id="ren-arena-price">+ 40 000 zł</span>
					</label>
				</div>
			</div>

			<!-- PRAWA KOLUMNA: WYNIK I PORÓWNANIE OSZCZĘDNOŚCI -->
			<div class="gf-ren-card">
				<div class="gf-ren-card-head">
					<h2 class="gf-ren-card-title">2. Porównanie kosztów: Nowa budowa vs Renowacja</h2>
					<p class="gf-ren-card-sub">Wyliczenie dla powierzchni <strong id="ren-area-label">252 m²</strong> (w tym +10% zapasu technologicznego).</p>
				</div>

				<div class="gf-ren-compare-box">
					<div class="gf-ren-bars">
						<div class="gf-ren-bar-item">
							<div class="gf-ren-bar-top">
								<span class="gf-ren-bar-name">Budowa boiska od zera (rozbiórka + nowa płyta betonowa 283 zł/m² + nawierzchnia)</span>
								<span class="gf-ren-bar-val" id="ren-newbuild-val">116 320 zł</span>
							</div>
							<div class="gf-ren-bar-track">
								<div class="gf-ren-bar-fill-old"></div>
							</div>
							<div class="gf-ren-bar-note">Wymaga ciężkiego sprzętu, wywozu gruzu i 4–6 tygodni robót budowlanych.</div>
						</div>

						<div class="gf-ren-bar-item is-highlight">
							<div class="gf-ren-bar-top">
								<span class="gf-ren-bar-name">Renowacja i malowanie na obecnym placu (Gamefields)</span>
								<span class="gf-ren-bar-val" id="ren-reno-val" style="color:#E53935;">44 075 zł</span>
							</div>
							<div class="gf-ren-bar-track">
								<div class="gf-ren-bar-fill-new" id="ren-progress-bar" style="width: 38%;"></div>
							</div>
							<div class="gf-ren-bar-note" id="ren-breakdown-note">
								W tym przygotowanie podłoża oraz malowanie wzoru z liniami gry.
							</div>
						</div>
					</div>
				</div>

				<div class="gf-ren-savings-banner">
					<div class="gf-ren-savings-top">
						<div>
							<span class="gf-ren-savings-tag" id="ren-save-pct">Oszczędzasz 62% budżetu</span>
							<div class="gf-ren-savings-amount" id="ren-save-val">72 245 zł</div>
						</div>
					</div>
					<p class="gf-ren-savings-sub" id="ren-vat-caption">
						Kwoty netto (do porównania w budżecie inwestycyjnym). Przełącz na Brutto u góry, jeśli rozliczasz dotację lub BO.
					</p>
					<div class="gf-ren-meta-grid">
						<div>Powierzchnia z zapasem:<strong id="ren-meta-area">277 m²</strong></div>
						<div>Czas prac na placu:<strong id="ren-meta-days">3–4 dni robocze</strong></div>
						<div>Gwarancja na powłokę:<strong>36 miesięcy</strong></div>
					</div>
				</div>

				<div class="gf-ren-actions">
					<a href="<?php echo esc_url( home_url( '/#kontakt' ) ); ?>" class="gf-ren-btn-primary" id="ren-cta-quote">
						Wyślij zdjęcie starego placu do bezpłatnej oceny →
					</a>
					<button type="button" class="gf-ren-btn-secondary" id="ren-copy-summary">
						Kopiuj kosztorys do oferty / wniosku
					</button>
				</div>
			</div>

		</section>

		<!-- 4 ETAPY PRAC -->
		<section class="gf-ren-steps">
			<div class="gf-ren-eyebrow">
				<span class="gf-ren-dot"></span>
				Technologia renowacji nawierzchni
			</div>
			<h2 class="gf-ren-card-title" style="font-size: 26px;">Jak zamieniamy szary asfalt w kolorowe boisko w 4 krokach?</h2>
			<div class="gf-ren-steps-grid">
				<div class="gf-ren-step">
					<div class="gf-ren-step-num">Dzień 1 / Diagnostyka i mycie</div>
					<h3>Czyszczenie ciśnieniowe</h3>
					<p>Usuwamy mech, pył i łuszczące się warstwy starej farby. Oceniamy spadki odwodnienia i otwieramy rysy skurczowe.</p>
				</div>
				<div class="gf-ren-step">
					<div class="gf-ren-step-num">Dzień 2 / Naprawa płyty</div>
					<h3>Szpachlowanie i gruntowanie</h3>
					<p>Wypełniamy spękania elastyczną masą bitumiczno-poliuretanową i nakładamy warstwę sczepną pod system sportowy.</p>
				</div>
				<div class="gf-ren-step">
					<div class="gf-ren-step-num">Dzień 3–4 / Wzór Gamefields</div>
					<h3>Malowanie warstwowe</h3>
					<p>Wyznaczamy geometrię wzoru z szablonów (min. 20 cm szerokości pasa) i nakładamy antypoślizgowe powłoki sportowe.</p>
				</div>
				<div class="gf-ren-step">
					<div class="gf-ren-step-num">Dzień 5 / Odbiór</div>
					<h3>Linie gry i otwarcie</h3>
					<p>Malujemy precyzyjne linie dyscypliny zgodnie z wymiarami związkowymi. Po 24h od ostatniej warstwy boisko jest gotowe do gry.</p>
				</div>
			</div>
		</section>

	</div>
</main>

<script>
(function() {
	const presets = <?php echo $json_presets; ?>;
	const presetMap = {};
	presets.forEach(p => { presetMap[p.id] = p; });

	const elPreset = document.getElementById('ren-preset');
	const elLen = document.getElementById('ren-len');
	const elWid = document.getElementById('ren-wid');
	const elCond = document.getElementById('ren-condition');
	const elAddArena = document.getElementById('ren-add-arena');
	const systemRadios = document.querySelectorAll('input[name="ren_system"]');
	const vatBtns = document.querySelectorAll('.gf-ren-vat-btn');

	let vatMode = 'net'; // 'net' | 'gross'

	const systemRates = {
		paint_mono: { rate: 78, newBuildRate: 283 + 78, label: 'Malowanie jednokolorowe (78 zł/m² netto)' },
		paint_pattern: { rate: 135, newBuildRate: 283 + 135, label: 'Malowanie we wzorze Gamefields (135 zł/m² netto)' },
		acrylic_pattern: { rate: 265, newBuildRate: 283 + 265, label: 'Akryl Hard Court + wzór Gamefields (265 zł/m² netto)' }
	};

	const condRates = {
		good: 0,
		medium: 24,
		worn: 48
	};

	const fmt = (val) => {
		const mult = vatMode === 'gross' ? 1.23 : 1;
		return Math.round(val * mult).toLocaleString('pl-PL') + ' zł';
	};

	function getSelectedSystem() {
		let val = 'paint_pattern';
		systemRadios.forEach(r => {
			const card = r.closest('.gf-ren-opt');
			if (r.checked) {
				val = r.value;
				if (card) card.classList.add('is-active');
			} else {
				if (card) card.classList.remove('is-active');
			}
		});
		return val;
	}

	function recalculate() {
		const len = Math.max(4, parseFloat(elLen.value) || 18);
		const wid = Math.max(4, parseFloat(elWid.value) || 14);
		const rawArea = Math.round(len * wid);
		const billedArea = Math.round(rawArea * 1.10); // +10% zapasu zgodnie ze standardem Gamefields

		const sysKey = getSelectedSystem();
		const sys = systemRates[sysKey];
		const prepRate = condRates[elCond.value] || 0;
		const arenaNet = elAddArena.checked ? 40000 : 0;

		const renoNet = billedArea * (sys.rate + prepRate) + arenaNet;
		const newBuildNet = billedArea * sys.newBuildRate + arenaNet;
		const savingsNet = Math.max(0, newBuildNet - renoNet);
		const savePct = newBuildNet > 0 ? Math.round((savingsNet / newBuildNet) * 100) : 0;

		document.getElementById('ren-area-label').textContent = rawArea + ' m²';
		document.getElementById('ren-meta-area').textContent = billedArea + ' m²';

		const presetObj = presetMap[elPreset.value] || presets[0];
		document.getElementById('ren-meta-days').textContent = presetObj.days;

		document.getElementById('ren-arena-price').textContent = '+ ' + fmt(40000);
		document.getElementById('ren-newbuild-val').textContent = fmt(newBuildNet);
		document.getElementById('ren-reno-val').textContent = fmt(renoNet);
		document.getElementById('ren-save-val').textContent = fmt(savingsNet);
		document.getElementById('ren-save-pct').textContent = 'Oszczędzasz ' + savePct + '% budżetu';

		const barRatio = newBuildNet > 0 ? Math.min(100, Math.max(15, Math.round((renoNet / newBuildNet) * 100))) : 40;
		document.getElementById('ren-progress-bar').style.width = barRatio + '%';

		document.getElementById('ren-breakdown-note').textContent =
			sys.label + (prepRate > 0 ? ' + naprawa podłoża (' + prepRate + ' zł/m² netto)' : '') +
			(elAddArena.checked ? ' + arena Panna Play' : '');

		document.getElementById('ren-vat-caption').textContent = vatMode === 'gross'
			? 'Kwoty brutto (zawierają 23% VAT — gotowe do wniosków dotacyjnych i Budżetu Obywatelskiego).'
			: 'Kwoty netto (do porównania w budżecie inwestycyjnym). Przełącz na Brutto u góry, jeśli rozliczasz dotację.';
	}

	elPreset.addEventListener('change', function() {
		const p = presetMap[this.value];
		if (p && p.id !== 'custom') {
			elLen.value = p.len;
			elWid.value = p.wid;
		}
		recalculate();
	});

	[elLen, elWid].forEach(inp => {
		inp.addEventListener('input', function() {
			elPreset.value = 'custom';
			recalculate();
		});
	});

	[elCond, elAddArena].forEach(el => el.addEventListener('change', recalculate));
	systemRadios.forEach(r => r.addEventListener('change', recalculate));

	vatBtns.forEach(btn => {
		btn.addEventListener('click', function() {
			vatBtns.forEach(b => b.classList.remove('is-active'));
			this.classList.add('is-active');
			vatMode = this.dataset.vat;
			recalculate();
		});
	});

	document.getElementById('ren-copy-summary').addEventListener('click', function() {
		const txt = [
			'SZACUNKOWY KOSZTORYS RENOWACJI BOISKA — GAMEFIELDS',
			'Wymiary placu: ' + elLen.value + ' × ' + elWid.value + ' m (' + document.getElementById('ren-area-label').textContent + ', z zapasem 10%: ' + document.getElementById('ren-meta-area').textContent + ')',
			'Zakres prac: ' + document.getElementById('ren-breakdown-note').textContent,
			'Koszt renowacji (' + (vatMode === 'gross' ? 'brutto' : 'netto') + '): ' + document.getElementById('ren-reno-val').textContent,
			'Porównanie z budową nowej płyty od zera: ' + document.getElementById('ren-newbuild-val').textContent + ' (' + document.getElementById('ren-save-pct').textContent + ')',
			'Szacowany czas realizacji: ' + document.getElementById('ren-meta-days').textContent
		].join('\n');

		navigator.clipboard.writeText(txt).then(() => {
			const orig = this.textContent;
			this.textContent = 'Skopiowano kosztorys ✓';
			setTimeout(() => { this.textContent = orig; }, 2200);
		});
	});

	recalculate();
})();
</script>

<?php
get_footer();
