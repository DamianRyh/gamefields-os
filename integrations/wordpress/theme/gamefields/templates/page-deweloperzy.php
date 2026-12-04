<?php
/**
 * Template Name: Deweloperzy i Spółdzielnie B2B (Gamefields)
 * Template Post Type: page
 *
 * Szablon podstrony B2B dla deweloperów mieszkaniowych, wspólnot i spółdzielni
 * dla motywu gamefields (v1.0.45+).
 * Lokalizacja w motywie: gamefields/templates/page-deweloperzy.php
 * Wykorzystuje natywne style (gft.css / gft-standard.css) oraz dane z data/studio-shop.json.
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

$dev_packages = array(
	array(
		'id'         => 'patio-compact',
		'code'       => 'GF-DEV-01',
		'tier'       => 'Patio / Małe osiedle (40–100 mieszkań)',
		'model'      => 'Panna Ring (Ø 5,0 m) lub Panna Octa (4,96 m)',
		'dims'       => 'Plac min. 7,0 × 7,0 m (pow. zabudowy ~20 m²)',
		'price_net'  => 49400,
		'desc'       => 'Kompaktowa arena z autorskim wzorem nawierzchni i cichym wykończeniem EPDM — mieści się na wewnętrznym dziedzińcu lub stropie garażu podziemnego.',
		'acoustic'   => 'Przekładki elastomerowe + cicha nawierzchnia EPDM (redukcja hałasu uderzeniowego pod oknami).',
	),
	array(
		'id'         => 'estate-standard',
		'code'       => 'GF-DEV-02',
		'tier'       => 'Osiedle wieloetapowe (100–300 mieszkań)',
		'model'      => 'Panna Play (Ø 6,0 m) lub Panna Court (7,14 × 5,57 m)',
		'dims'       => 'Plac min. 8,0 × 8,0 m lub 9,2 × 7,6 m',
		'price_net'  => 53200,
		'desc'       => 'Wyróżnik architektoniczny części wspólnych — arena spójna kolorystycznie z elewacją i małą architekturą osiedla (dowolny RAL + wzór na bandach).',
		'acoustic'   => 'Sztywne moduły stalowe bez brzęczących przęseł siatkowych + bramki bez siatek.',
	),
	array(
		'id'         => 'park-flagship',
		'code'       => 'GF-DEV-03',
		'tier'       => 'Duży kompleks mieszkaniowy / Strefa rekreacji (300+ mieszkań)',
		'model'      => 'Street Arena 15 (15 × 10 m) lub Panna Octa Cage 180 (Ø 6 m)',
		'dims'       => 'Plac min. 17,0 × 12,0 m lub 8,0 × 8,0 m',
		'price_net'  => 171200,
		'desc'       => 'Pełnowymiarowe boisko 3 na 3 lub wysoka klatka 1,80 m przy granicy działki i ciągach komunikacyjnych — zero piłek wpadających na parkingi i rabaty.',
		'acoustic'   => 'Wysokie bandy zatrzymujące piłkę w polu gry + opcjonalna sztuczna trawa lub akryl.',
	),
);

$json_dev = wp_json_encode( $dev_packages, JSON_UNESCAPED_UNICODE );
?>

<style>
/* Izolowane style podstrony Deweloperzy i Spółdzielnie — spójne z gft.css i Studio Damiana Gawrycha */
.gf-dev-page {
	background-color: #F7F7F5;
	color: #141413;
	font-family: 'GHInter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
	padding-bottom: 96px;
}
.gf-dev-container {
	max-width: 1280px;
	margin: 0 auto;
	padding: 0 24px;
}
.gf-dev-eyebrow {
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
.gf-dev-dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: #E53935;
}
.gf-dev-hero {
	padding: 56px 0 40px;
	border-bottom: 1px solid #E2E2DE;
}
.gf-dev-hero-grid {
	display: grid;
	grid-template-columns: 1.35fr 0.65fr;
	gap: 32px;
	align-items: end;
}
.gf-dev-title {
	font-size: clamp(32px, 4.4vw, 54px);
	line-height: 1.06;
	font-weight: 600;
	letter-spacing: -0.03em;
	margin: 0 0 18px;
}
.gf-dev-lead {
	font-size: 17px;
	line-height: 1.55;
	color: #4A4A46;
	max-width: 650px;
	margin: 0;
}
.gf-dev-hero-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 22px 24px;
}
.gf-dev-hero-card-label {
	font-size: 12px;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #6B6B66;
	margin-bottom: 6px;
}
.gf-dev-hero-card-val {
	font-size: 24px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin-bottom: 8px;
}
.gf-dev-hero-card-sub {
	font-size: 13px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0;
}

/* 4 przewagi dla dewelopera i zarządcy wspólnoty */
.gf-dev-pillars {
	display: grid;
	grid-template-columns: repeat(4, 1fr);
	gap: 16px;
	margin: 32px 0 48px;
}
.gf-dev-pillar {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 12px;
	padding: 20px;
}
.gf-dev-pillar-num {
	font-size: 12px;
	font-weight: 600;
	color: #E53935;
	margin-bottom: 8px;
}
.gf-dev-pillar h3 {
	font-size: 16px;
	font-weight: 600;
	margin: 0 0 6px;
}
.gf-dev-pillar p {
	font-size: 13.5px;
	line-height: 1.45;
	color: #5A5A55;
	margin: 0;
}

/* Sekcja: Kalkulator ROI na mieszkanie + Rozwiązanie problemu hałasu */
.gf-dev-workspace {
	display: grid;
	grid-template-columns: 1fr 1.1fr;
	gap: 28px;
	align-items: start;
}
.gf-dev-panel {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 16px;
	padding: 28px;
}
.gf-dev-panel-title {
	font-size: 21px;
	font-weight: 600;
	letter-spacing: -0.02em;
	margin: 0 0 4px;
}
.gf-dev-panel-sub {
	font-size: 13.5px;
	color: #6B6B66;
	margin: 0 0 22px;
}
.gf-dev-field {
	margin-bottom: 18px;
}
.gf-dev-label {
	display: flex;
	justify-content: space-between;
	align-items: center;
	font-size: 13px;
	font-weight: 600;
	margin-bottom: 7px;
}
.gf-dev-label span {
	font-weight: 400;
	color: #6B6B66;
	font-size: 12px;
}
.gf-dev-range {
	width: 100%;
	accent-color: #E53935;
	cursor: pointer;
}
.gf-dev-select {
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

/* Karta wyniku ROI / Kosztu na lokal */
.gf-dev-roi-box {
	background: #141413;
	color: #FFFFFF;
	border-radius: 14px;
	padding: 22px 24px;
	margin-top: 20px;
}
.gf-dev-roi-grid {
	display: grid;
	grid-template-columns: 1fr 1fr;
	gap: 16px;
	margin-bottom: 14px;
}
.gf-dev-roi-label {
	font-size: 11.5px;
	text-transform: uppercase;
	letter-spacing: 0.05em;
	color: #A8A8A2;
	margin-bottom: 4px;
}
.gf-dev-roi-val {
	font-size: 28px;
	font-weight: 600;
	letter-spacing: -0.02em;
	color: #FFFFFF;
}
.gf-dev-roi-val.is-accent {
	color: #FF6B6B;
}
.gf-dev-roi-note {
	font-size: 13px;
	line-height: 1.48;
	color: #D4D4CE;
	padding-top: 12px;
	border-top: 1px solid rgba(255,255,255,0.14);
	margin: 0;
}

/* Sekcja Akustyka i Sąsiedztwo */
.gf-dev-acoustic-card {
	background: #FAFAF8;
	border: 1px solid #DCDCD6;
	border-radius: 14px;
	padding: 22px;
	margin-bottom: 18px;
	background-image: linear-gradient(to right, rgba(0,0,0,0.025) 1px, transparent 1px),
	                  linear-gradient(to bottom, rgba(0,0,0,0.025) 1px, transparent 1px);
	background-size: 20px 20px;
}
.gf-dev-acoustic-row {
	background: #FFFFFF;
	border: 1px solid #E6E6E1;
	border-radius: 10px;
	padding: 14px 16px;
	margin-bottom: 10px;
}
.gf-dev-acoustic-row:last-child {
	margin-bottom: 0;
}
.gf-dev-acoustic-row h4 {
	font-size: 14.5px;
	font-weight: 600;
	margin: 0 0 4px;
	color: #141413;
}
.gf-dev-acoustic-row p {
	font-size: 13px;
	line-height: 1.48;
	color: #4A4A46;
	margin: 0;
}

/* Pakiety osiedlowe */
.gf-dev-packs {
	margin-top: 56px;
	padding-top: 44px;
	border-top: 1px solid #E2E2DE;
}
.gf-dev-packs-grid {
	display: grid;
	grid-template-columns: repeat(3, 1fr);
	gap: 20px;
	margin-top: 24px;
}
.gf-dev-pack-card {
	background: #FFFFFF;
	border: 1px solid #E2E2DE;
	border-radius: 14px;
	padding: 24px;
	display: flex;
	flex-direction: column;
	justify-content: space-between;
}
.gf-dev-pack-code {
	font-size: 11.5px;
	font-weight: 600;
	color: #E53935;
	margin-bottom: 6px;
}
.gf-dev-pack-title {
	font-size: 18px;
	font-weight: 600;
	margin: 0 0 6px;
}
.gf-dev-pack-model {
	font-size: 13.5px;
	font-weight: 600;
	color: #141413;
	margin: 0 0 10px;
}
.gf-dev-pack-desc {
	font-size: 13.5px;
	line-height: 1.5;
	color: #4A4A46;
	margin: 0 0 16px;
}
.gf-dev-pack-foot {
	padding-top: 14px;
	border-top: 1px solid #ECECE8;
}
.gf-dev-pack-price {
	font-size: 20px;
	font-weight: 600;
	margin-bottom: 4px;
}
.gf-dev-pack-dims {
	font-size: 12px;
	color: #6B6B66;
}

/* Przyciski */
.gf-dev-actions {
	display: flex;
	flex-wrap: wrap;
	gap: 10px;
	margin-top: 20px;
}
.gf-dev-btn-primary {
	background: #E53935;
	color: #FFFFFF;
	border: none;
	border-radius: 999px;
	padding: 12px 22px;
	font-size: 14px;
	font-weight: 600;
	cursor: pointer;
	text-decoration: none;
	display: inline-flex;
	align-items: center;
	gap: 8px;
}
.gf-dev-btn-primary:hover {
	background: #C62828;
	color: #FFFFFF;
}
.gf-dev-btn-outline {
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

@media (max-width: 980px) {
	.gf-dev-hero-grid,
	.gf-dev-workspace {
		grid-template-columns: 1fr;
	}
	.gf-dev-pillars {
		grid-template-columns: repeat(2, 1fr);
	}
	.gf-dev-packs-grid {
		grid-template-columns: 1fr;
	}
}
@media (max-width: 600px) {
	.gf-dev-pillars,
	.gf-dev-roi-grid {
		grid-template-columns: 1fr;
	}
}
</style>

<main id="primary" class="gf-dev-page">
	<div class="gf-dev-container">

		<!-- HERO -->
		<section class="gf-dev-hero">
			<div class="gf-dev-hero-grid">
				<div>
					<div class="gf-dev-eyebrow">
						<span class="gf-dev-dot"></span>
						B2B · Deweloperzy mieszkaniowi · Spółdzielnie · Zarządcy nieruchomości
					</div>
					<h1 class="gf-dev-title">Infrastruktura sportowa, która sprzedaje mieszkania i nie budzi sąsiadów.</h1>
					<p class="gf-dev-lead">
						Zamiast kolejnego katalogowego placu zabaw, który po dwóch latach wymaga napraw, zaprojektuj na osiedlu autorską arenę Gamefields. Koszt rozkłada się na kilkaset złotych na jedno mieszkanie, a zamknięta konstrukcja z tłumieniem drgań chroni elewacje, parkingi i spokój mieszkańców.
					</p>
				</div>
				<div class="gf-dev-hero-card">
					<div class="gf-dev-hero-card-label">Efekt w budżecie inwestycji</div>
					<div class="gf-dev-hero-card-val">~350–650 zł / mieszkanie</div>
					<p class="gf-dev-hero-card-sub">
						Jednorazowy wydatek w budżecie zagospodarowania terenu (PZT) budujący przewagę marketingową biura sprzedaży i wartość części wspólnych na lata.
					</p>
				</div>
			</div>
		</section>

		<!-- 4 FILARY DLA DEWELOPERA I WSPÓLNOTY -->
		<section class="gf-dev-pillars">
			<div class="gf-dev-pillar">
				<div class="gf-dev-pillar-num">01 / Placemaking</div>
				<h3>Spójność z architekturą</h3>
				<p>Konstrukcja malowana w dowolny kolor RAL z projektu elewacji + autorski wzór nawierzchni widoczny z wyższych pięter i balkonów.</p>
			</div>
			<div class="gf-dev-pillar">
				<div class="gf-dev-pillar-num">02 / Akustyka</div>
				<h3>Cicha praca pod oknami</h3>
				<p>Sztywne moduły skręcane z przekładkami tłumiącymi oraz warianty z nawierzchnią EPDM mogą ograniczać hałas; efekt zależy od rozwiązania i warunków montażu.</p>
			</div>
			<div class="gf-dev-pillar">
				<div class="gf-dev-pillar-num">03 / Ochrona mienia</div>
				<h3>Zero piłek na autach i oknach</h3>
				<p>Pełne stalowe bandy (od 0,90 m do 1,80 m) zatrzymują piłkę wewnątrz areny — brak szkód w zaparkowanych autach i zieleni osiedlowej.</p>
			</div>
			<div class="gf-dev-pillar">
				<div class="gf-dev-pillar-num">04 / Eksploatacja</div>
				<h3>Brak kosztów dla wspólnoty</h3>
				<p>Po przekazaniu osiedla wspólnocie zarządca nie ponosi kosztów wymiany siatek czy przeglądów ruchomych mechanizmów.</p>
			</div>
		</section>

		<!-- KALKULATOR KOSZTU NA MIESZKANIE + AKUSTYKA -->
		<section class="gf-dev-workspace">

			<!-- LEWA KOLUMNA: KALKULATOR INWESTYCYJNY -->
			<div class="gf-dev-panel">
				<h2 class="gf-dev-panel-title">1. Kalkulator kosztu w przeliczeniu na lokal</h2>
				<p class="gf-dev-panel-sub">Sprawdź, jaki ułamek budżetu PZT stanowi kompletna arena z autorskim wzorem.</p>

				<div class="gf-dev-field">
					<label class="gf-dev-label" for="dev-units">
						Liczba mieszkań w inwestycji / spółdzielni:
						<strong id="dev-units-val" style="color:#141413; font-size:14px;">140 lokali</strong>
					</label>
					<input type="range" id="dev-units" class="gf-dev-range" min="20" max="600" step="10" value="140">
				</div>

				<div class="gf-dev-field">
					<label class="gf-dev-label" for="dev-flat-price">
						Średnia cena mieszkania (do wyliczenia udziału w %):
						<strong id="dev-flat-price-val" style="color:#141413; font-size:14px;">750 000 zł</strong>
					</label>
					<input type="range" id="dev-flat-price" class="gf-dev-range" min="400000" max="1800000" step="50000" value="750000">
				</div>

				<div class="gf-dev-field">
					<label class="gf-dev-label" for="dev-model">Wybrany wariant areny</label>
					<select id="dev-model" class="gf-dev-select">
						<option value="49400">Panna Ring (Ø 5 m) + wzór nawierzchni — 49 400 zł netto</option>
						<option value="53200" selected>Panna Play (Ø 6 m) + wzór nawierzchni — 53 200 zł netto</option>
						<option value="71600">Panna Octa Cage 180 (banda 1,8 m) + wzór — 71 600 zł netto</option>
						<option value="87800">Panna Court (7,14 × 5,57 m) + wzór — 87 800 zł netto</option>
						<option value="171200">Street Arena 15 (15 × 10 m, 3 na 3) + wzór — 171 200 zł netto</option>
					</select>
				</div>

				<div class="gf-dev-roi-box">
					<div class="gf-dev-roi-grid">
						<div>
							<div class="gf-dev-roi-label">Koszt areny na 1 mieszkanie</div>
							<div class="gf-dev-roi-val is-accent" id="dev-per-unit">380 zł</div>
						</div>
						<div>
							<div class="gf-dev-roi-label">Udział w cenie mieszkania</div>
							<div class="gf-dev-roi-val" id="dev-pct-unit">0,05%</div>
						</div>
					</div>
					<p class="gf-dev-roi-note" id="dev-roi-summary">
						Całkowity budżet inwestycji (53 200 zł netto) zwraca się już przy sprzedaży pierwszego lokalu dzięki atrakcyjniejszej strefie rekreacyjnej dla rodzin i młodzieży.
					</p>
				</div>

				<div class="gf-dev-actions">
					<a href="<?php echo esc_url( home_url( '/#kontakt' ) ); ?>" class="gf-dev-btn-primary">
						Zamów wycenę i wizualizację dla inwestycji →
					</a>
					<a href="<?php echo esc_url( home_url( '/gamefields-lab/' ) ); ?>" class="gf-dev-btn-outline">
						Dobierz kolory w Studio 3D ↗
					</a>
				</div>
			</div>

			<!-- PRAWA KOLUMNA: AKUSTYKA I OBAWY MIESZKAŃCÓW -->
			<div class="gf-dev-panel">
				<h2 class="gf-dev-panel-title">2. Akustyka i sąsiedztwo — jak rozwiązujemy obawę o hałas?</h2>
				<p class="gf-dev-panel-sub">Najczęstsza obawa zarządów wspólnot i deweloperów przy lokalizacji boiska blisko budynków.</p>

				<div class="gf-dev-acoustic-card">
					<div class="gf-dev-acoustic-row">
						<h4>Brak luźnych przęseł siatkowych (zero metalicznego brzęczenia)</h4>
						<p>Tradycyjne „klatki” z paneli ogrodzeniowych z drutu wpadają w rezonans przy każdym uderzeniu piłki. W Gamefields pełne panele są sztywno skręcane na przekładkach elastomerowych — dźwięk jest krótki i stłumiony.</p>
					</div>
					<div class="gf-dev-acoustic-row">
						<h4>Ciche nawierzchnie pod oknami: EPDM lub sztuczna trawa</h4>
						<p>Dla wewnętrznych dziedzińców i patiów rekomendujemy wylewaną nawierzchnię poliuretanową EPDM lub sztuczną trawę, które dodatkowo tłumią odgłos kozłowania piłki i kroków graczy.</p>
					</div>
					<div class="gf-dev-acoustic-row">
						<h4>Kompaktowy obrys = łatwe odsunięcie od okien parteru</h4>
						<p>Areny Panna Ring (Ø 5 m) i Panna Play (Ø 6 m) potrzebują zaledwie 7–8 m placu, dzięki czemu łatwo wkomponować je w zieloną strefę buforową osiedla z dala od elewacji.</p>
					</div>
					<div class="gf-dev-acoustic-row">
						<h4>Personalizacja marki dewelopera / nazwa osiedla</h4>
						<p>Na bandach (Art Panels) oraz w geometrii nawierzchni możemy dyskretnie wpleść kolorystykę identyfikacji osiedla, tworząc spójną wizytówkę inwestycji.</p>
					</div>
				</div>
			</div>

		</section>

		<!-- GOTOWE PAKIETY OSIEDLOWE -->
		<section class="gf-dev-packs">
			<div class="gf-dev-eyebrow">
				<span class="gf-dev-dot"></span>
				Rekomendowane konfiguracje B2B
			</div>
			<h2 class="gf-dev-panel-title" style="font-size: 26px;">Trzy sprawdzone scenariusze dla inwestycji mieszkaniowych</h2>
			<div class="gf-dev-packs-grid">
				<?php foreach ( $dev_packages as $pkg ) : ?>
					<article class="gf-dev-pack-card">
						<div>
							<div class="gf-dev-pack-code"><?php echo esc_html( $pkg['code'] . ' · ' . $pkg['tier'] ); ?></div>
							<h3 class="gf-dev-pack-title"><?php echo esc_html( $pkg['model'] ); ?></h3>
							<p class="gf-dev-pack-desc"><?php echo esc_html( $pkg['desc'] ); ?></p>
							<p class="gf-dev-pack-desc" style="font-size:12.5px; color:#6B6B66;">
								<strong>Akustyka:</strong> <?php echo esc_html( $pkg['acoustic'] ); ?>
							</p>
						</div>
						<div class="gf-dev-pack-foot">
							<div class="gf-dev-pack-price">od <?php echo esc_html( number_format( $pkg['price_net'], 0, ',', ' ' ) ); ?> zł netto</div>
							<div class="gf-dev-pack-dims"><?php echo esc_html( $pkg['dims'] ); ?> · cena z płytą i wzorem</div>
						</div>
					</article>
				<?php endforeach; ?>
			</div>
		</section>

	</div>
</main>

<script>
(function() {
	const elUnits = document.getElementById('dev-units');
	const elFlat = document.getElementById('dev-flat-price');
	const elModel = document.getElementById('dev-model');

	function updateDevROI() {
		const units = parseInt(elUnits.value, 10) || 140;
		const flatPrice = parseInt(elFlat.value, 10) || 750000;
		const arenaNet = parseInt(elModel.value, 10) || 53200;

		const perUnit = Math.round(arenaNet / units);
		const pct = ((perUnit / flatPrice) * 100).toFixed(3).replace('.', ',') + '%';

		document.getElementById('dev-units-val').textContent = units + ' lokali';
		document.getElementById('dev-flat-price-val').textContent = flatPrice.toLocaleString('pl-PL') + ' zł';
		document.getElementById('dev-per-unit').textContent = perUnit.toLocaleString('pl-PL') + ' zł';
		document.getElementById('dev-pct-unit').textContent = pct;

		document.getElementById('dev-roi-summary').textContent =
			'Przy ' + units + ' mieszkaniach koszt kompletnej areny (' + arenaNet.toLocaleString('pl-PL') +
			' zł netto) to zaledwie ' + perUnit.toLocaleString('pl-PL') +
			' zł na jeden lokal (' + pct + ' jego ceny) — bez stałych kosztów serwisu dla przyszłej wspólnoty.';
	}

	[elUnits, elFlat, elModel].forEach(el => {
		el.addEventListener('input', updateDevROI);
		el.addEventListener('change', updateDevROI);
	});

	updateDevROI();
})();
</script>

<?php
get_footer();
