<?php
/**
 * Gamefields Lab on gamefields.eu (1.0.42): the Lab creator served from the theme (lab/), photos and films made in the
 * browser (lab/lab-share.js) and the public Galeria Lab.
 *
 * - Works: post type gf_lab_work (not public, wp-admin → Galeria Lab). Published at once, like the Studio Workshop;
 *   hide = move to draft, delete = trash. The images and the film are attachments of the work and go with it.
 * - REST gflab/v1: GET config, GET works, GET works/{id}, POST works (multipart), DELETE works/{id} (author key),
 *   POST|DELETE works/{id}/like, POST works/{id}/remix, POST works/{id}/report (3 reports hide the work, owner e-mail).
 *   GET asset?p=arenas/… serves the Studio's Panna models (20+ MB, not in the theme package) from a local copy.
 * - Limits: 3 publications per 10 minutes and 12 per day per network (salted hash, the address itself is not stored).
 * - The project state is public (remix); a custom image from the creator (state.art) is never stored.
 */

defined( 'ABSPATH' ) || exit;

const GFLAB_STUDIO      = 'https://gamefields-studio.ryhfs90.chatgpt.site/';
const GFLAB_MAX_IMAGES  = 4;
const GFLAB_IMAGE_BYTES = 6291456;   // 6 MB per photo before re-encoding
const GFLAB_VIDEO_BYTES = 26214400;  // 25 MB film (6–10 s H.264 is ~5–8 MB)
const GFLAB_STATE_BYTES = 16000;

function gflab_lab_url( $query = '' ) {
	return get_template_directory_uri() . '/lab/index.html' . ( $query ? '?' . ltrim( $query, '?' ) : '' );
}

/** Sports known to the Lab (sports.json) + the two special modes. */
function gflab_modes() {
	return array(
		'basketball-3x3'      => 'Koszykówka 3×3',
		'basketball-full'     => 'Koszykówka',
		'tennis'              => 'Tenis',
		'padel'               => 'Padel',
		'volleyball'          => 'Siatkówka',
		'pickleball'          => 'Pickleball',
		'futsal'              => 'Futsal',
		'teqball'             => 'Teqball',
		'street-football-3x3' => 'Piłka uliczna 3×3',
		'multisport'          => 'Boisko wielofunkcyjne',
		'panna'               => 'Panna',
		'wild-bloom'          => 'Wild Bloom',
		'optical-motion'      => 'Optical Motion',
	);
}

/** Where the Lab opens a work: query string for lab/index.html. */
function gflab_lab_query( $mode, $arena = '' ) {
	if ( 'wild-bloom' === $mode || 'optical-motion' === $mode ) {
		return 'collection=' . $mode;
	}
	if ( 'panna' === $mode ) {
		return 'sport=panna' . ( $arena ? '&arena=' . rawurlencode( $arena ) : '' );
	}
	return 'sport=' . rawurlencode( $mode );
}

/* ---------- post type ---------- */
add_action( 'init', function () {
	register_post_type( 'gf_lab_work', array(
		'labels'          => array(
			'name'          => 'Galeria Lab',
			'singular_name' => 'Praca Lab',
			'all_items'     => 'Wszystkie prace',
			'edit_item'     => 'Praca Lab',
			'search_items'  => 'Szukaj prac',
			'not_found'     => 'Brak prac',
		),
		'public'          => false,
		'show_ui'         => true,
		'show_in_menu'    => true,
		'show_in_rest'    => false,
		'menu_icon'       => 'dashicons-format-gallery',
		'menu_position'   => 26,
		'supports'        => array( 'title', 'thumbnail' ),
		'capability_type' => 'post',
		'map_meta_cap'    => true,
		'capabilities'    => array( 'create_posts' => 'do_not_allow' ),
	) );
} );

/* The work's photos and film are removed with it. */
add_action( 'before_delete_post', function ( $post_id ) {
	if ( 'gf_lab_work' !== get_post_type( $post_id ) ) {
		return;
	}
	foreach ( get_children( array( 'post_parent' => $post_id, 'post_type' => 'attachment', 'fields' => 'ids' ) ) as $att ) {
		wp_delete_attachment( $att, true );
	}
} );

/* wp-admin list: thumbnail, author nickname, mode, likes, reports, link. */
add_filter( 'manage_gf_lab_work_posts_columns', function ( $cols ) {
	return array(
		'cb'        => $cols['cb'],
		'gflab_img' => 'Podgląd',
		'title'     => 'Tytuł',
		'gflab_who' => 'Pseudonim',
		'gflab_mod' => 'Sport',
		'gflab_num' => 'Polubienia / remiksy',
		'gflab_rep' => 'Zgłoszenia',
		'date'      => 'Data',
	);
} );
add_action( 'manage_gf_lab_work_posts_custom_column', function ( $col, $id ) {
	$modes = gflab_modes();
	switch ( $col ) {
		case 'gflab_img':
			echo get_the_post_thumbnail( $id, array( 80, 100 ) );
			if ( get_post_meta( $id, '_gflab_video', true ) ) {
				echo '<br><small>▶ film</small>';
			}
			break;
		case 'gflab_who':
			echo esc_html( (string) get_post_meta( $id, '_gflab_nickname', true ) ?: '—' );
			echo get_post_meta( $id, '_gflab_social', true ) ? '<br><small>zgoda na social media</small>' : '';
			break;
		case 'gflab_mod':
			$m = (string) get_post_meta( $id, '_gflab_mode', true );
			echo esc_html( $modes[ $m ] ?? $m );
			break;
		case 'gflab_num':
			echo (int) get_post_meta( $id, '_gflab_likes', true ) . ' / ' . (int) get_post_meta( $id, '_gflab_remixes', true );
			break;
		case 'gflab_rep':
			$n = (int) get_post_meta( $id, '_gflab_reports', true );
			echo $n ? '<b style="color:#b32d2e">' . $n . '</b>' : '0';
			break;
	}
}, 10, 2 );
add_filter( 'post_row_actions', function ( $actions, $post ) {
	if ( 'gf_lab_work' === $post->post_type ) {
		unset( $actions['inline hide-if-no-js'] );
		if ( 'publish' === $post->post_status ) {
			$actions['gflab_view'] = '<a href="' . esc_url( gflab_work_url( $post->ID ) ) . '" target="_blank">Zobacz w galerii</a>';
			$actions['gflab_hide'] = '<a href="' . esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=gflab_hide&id=' . $post->ID ), 'gflab_hide_' . $post->ID ) ) . '">Ukryj</a>';
		} else {
			$actions['gflab_show'] = '<a href="' . esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=gflab_show&id=' . $post->ID ), 'gflab_show_' . $post->ID ) ) . '">Pokaż w galerii</a>';
		}
	}
	return $actions;
}, 10, 2 );
foreach ( array( 'hide' => 'draft', 'show' => 'publish' ) as $gflab_action => $gflab_status ) {
	add_action( 'admin_post_gflab_' . $gflab_action, function () use ( $gflab_action, $gflab_status ) {
		$id = isset( $_GET['id'] ) ? absint( $_GET['id'] ) : 0;
		check_admin_referer( 'gflab_' . $gflab_action . '_' . $id );
		if ( ! $id || 'gf_lab_work' !== get_post_type( $id ) || ! current_user_can( 'edit_post', $id ) ) {
			wp_die( 'Brak uprawnień.' );
		}
		wp_update_post( array( 'ID' => $id, 'post_status' => $gflab_status ) );
		if ( 'publish' === $gflab_status ) {
			update_post_meta( $id, '_gflab_reports', 0 );
			delete_post_meta( $id, '_gflab_reporters' );
		}
		wp_safe_redirect( admin_url( 'edit.php?post_type=gf_lab_work' ) );
		exit;
	} );
}
/* Edit screen: what the visitor published (read-only). */
add_action( 'add_meta_boxes_gf_lab_work', function () {
	add_meta_box( 'gflab_media', 'Opublikowane materiały', function ( $post ) {
		foreach ( (array) get_post_meta( $post->ID, '_gflab_images', true ) as $att ) {
			echo wp_get_attachment_image( (int) $att, 'medium', false, array( 'style' => 'margin:0 8px 8px 0;max-width:220px;height:auto' ) );
		}
		$v = (int) get_post_meta( $post->ID, '_gflab_video', true );
		if ( $v ) {
			echo '<p><video src="' . esc_url( wp_get_attachment_url( $v ) ) . '" controls style="max-width:320px;max-height:420px"></video></p>';
		}
		$modes = gflab_modes();
		$m     = (string) get_post_meta( $post->ID, '_gflab_mode', true );
		printf( '<p>Sport: <b>%s</b> · pseudonim: <b>%s</b> · zgoda na social media: <b>%s</b> · zgłoszenia: <b>%d</b></p>', esc_html( $modes[ $m ] ?? $m ), esc_html( (string) get_post_meta( $post->ID, '_gflab_nickname', true ) ?: '—' ), get_post_meta( $post->ID, '_gflab_social', true ) ? 'tak' : 'nie', (int) get_post_meta( $post->ID, '_gflab_reports', true ) );
		echo '<p><a href="' . esc_url( gflab_work_url( $post->ID ) ) . '" target="_blank">Zobacz w galerii</a> · <a href="' . esc_url( gflab_lab_url( gflab_lab_query( $m, (string) get_post_meta( $post->ID, '_gflab_arena', true ) ) ) ) . '" target="_blank">Otwórz Lab</a></p>';
		echo '<p class="description">Ukrycie: zmień status na Szkic (albo „Ukryj” na liście). Usunięcie z kosza usuwa też zdjęcia i film.</p>';
	}, 'gf_lab_work', 'normal', 'high' );
} );

/* ---------- helpers ---------- */
function gflab_work_url( $id ) {
	return add_query_arg( 'praca', gflab_public_id( $id ), home_url( '/gamefields-lab/' ) ) . '#galeria-lab';
}
function gflab_public_id( $id ) {
	return (string) get_post_meta( $id, '_gflab_uid', true );
}
function gflab_find( $uid, $any_status = false ) {
	if ( ! is_string( $uid ) || ! preg_match( '/^[a-f0-9]{16}$/', $uid ) ) {
		return null;
	}
	$q = get_posts( array(
		'post_type'      => 'gf_lab_work',
		'post_status'    => $any_status ? array( 'publish', 'draft', 'pending' ) : 'publish',
		'meta_key'       => '_gflab_uid',
		'meta_value'     => $uid,
		'posts_per_page' => 1,
		'no_found_rows'  => true,
	) );
	return $q ? $q[0] : null;
}
function gflab_network() {
	$ip = isset( $_SERVER['REMOTE_ADDR'] ) ? (string) $_SERVER['REMOTE_ADDR'] : 'local';
	return hash_hmac( 'sha256', $ip, wp_salt( 'nonce' ) . 'gflab' );
}
function gflab_same_origin( WP_REST_Request $r ) {
	$origin = (string) $r->get_header( 'origin' );
	if ( '' === $origin ) {
		$origin = (string) $r->get_header( 'referer' );
	}
	$host = wp_parse_url( home_url(), PHP_URL_HOST );
	$got  = $origin ? wp_parse_url( $origin, PHP_URL_HOST ) : '';
	return $got && strtolower( (string) $got ) === strtolower( (string) $host );
}
function gflab_error( $message, $status ) {
	return new WP_Error( 'gflab', $message, array( 'status' => $status ) );
}
function gflab_clean_text( $text, $max ) {
	$text = trim( preg_replace( '/\s+/u', ' ', wp_strip_all_tags( (string) $text ) ) );
	if ( preg_match( '#(https?:|www\.|\.(com|pl|eu|net|org)\b|@)#i', $text ) ) {
		return false;
	}
	return mb_substr( $text, 0, $max );
}
/** Public state: no custom images (data: URLs) and nothing larger than the limit. */
function gflab_clean_state( $raw ) {
	$state = json_decode( (string) $raw, true );
	if ( ! is_array( $state ) ) {
		return null;
	}
	$strip = function ( $v ) use ( &$strip ) {
		if ( is_array( $v ) ) {
			$out = array();
			foreach ( $v as $k => $x ) {
				$y = $strip( $x );
				if ( null !== $y || null === $x ) {
					$out[ $k ] = $y;
				}
			}
			return $out;
		}
		if ( is_string( $v ) && ( 0 === stripos( $v, 'data:' ) || strlen( $v ) > 300 ) ) {
			return null;
		}
		return is_scalar( $v ) || null === $v ? $v : null;
	};
	$state        = $strip( $state );
	$state['art'] = null;
	$json         = wp_json_encode( $state );
	return ( $json && strlen( $json ) <= GFLAB_STATE_BYTES ) ? $json : null;
}
function gflab_item( WP_Post $p, $full = false ) {
	$modes  = gflab_modes();
	$mode   = (string) get_post_meta( $p->ID, '_gflab_mode', true );
	$images = array();
	foreach ( (array) get_post_meta( $p->ID, '_gflab_images', true ) as $att ) {
		$att  = (int) $att;
		$full_src = wp_get_attachment_image_src( $att, 'full' );
		$card = wp_get_attachment_image_src( $att, 'medium_large' );
		if ( $full_src ) {
			$images[] = array( 'full' => $full_src[0], 'w' => $full_src[1], 'h' => $full_src[2], 'card' => $card ? $card[0] : $full_src[0] );
		}
	}
	$video = (int) get_post_meta( $p->ID, '_gflab_video', true );
	$desc  = json_decode( (string) get_post_meta( $p->ID, '_gflab_describe', true ), true );
	$item  = array(
		'id'        => gflab_public_id( $p->ID ),
		'title'     => get_the_title( $p ),
		'nickname'  => (string) get_post_meta( $p->ID, '_gflab_nickname', true ) ?: null,
		'mode'      => $mode,
		'modeLabel' => $modes[ $mode ] ?? $mode,
		'createdAt' => get_post_time( 'c', true, $p ),
		'images'    => $images,
		'video'     => $video ? wp_get_attachment_url( $video ) : null,
		'likes'     => (int) get_post_meta( $p->ID, '_gflab_likes', true ),
		'remixes'   => (int) get_post_meta( $p->ID, '_gflab_remixes', true ),
		'pattern'   => is_array( $desc ) ? (string) ( $desc['pattern'] ?? '' ) : '',
		'palette'   => is_array( $desc ) ? (string) ( $desc['palette'] ?? '' ) : '',
		'colors'    => is_array( $desc ) && is_array( $desc['colors'] ?? null ) ? array_values( array_filter( $desc['colors'], function ( $c ) { return is_string( $c ) && preg_match( '/^#[0-9a-f]{6}$/i', $c ); } ) ) : array(),
		'url'       => gflab_work_url( $p->ID ),
		'liked'     => in_array( gflab_network(), (array) get_post_meta( $p->ID, '_gflab_voters', true ), true ),
	);
	if ( $full ) {
		$item['state'] = json_decode( (string) get_post_meta( $p->ID, '_gflab_state', true ), true );
		$item['lab']   = gflab_lab_url( gflab_lab_query( $mode, (string) get_post_meta( $p->ID, '_gflab_arena', true ) ) );
	}
	return $item;
}
function gflab_nocache( $response ) {
	if ( function_exists( 'do_action' ) ) {
		do_action( 'litespeed_control_set_nocache', 'gamefields lab gallery' );
	}
	$response = rest_ensure_response( $response );
	if ( $response instanceof WP_REST_Response ) {
		$response->header( 'Cache-Control', 'no-store' );
		$response->header( 'X-Robots-Tag', 'noindex' );
	}
	return $response;
}

/** Stores one uploaded file as an attachment of the work. Images are re-encoded (no metadata, no hidden content). */
function gflab_store_file( $file, $work_id, $kind ) {
	if ( ! is_array( $file ) || UPLOAD_ERR_OK !== (int) $file['error'] || ! is_uploaded_file( $file['tmp_name'] ) ) {
		return gflab_error( 'Nie udało się przesłać pliku. Spróbuj ponownie.', 400 );
	}
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$tmp  = $file['tmp_name'];
	$size = (int) filesize( $tmp );
	if ( 'image' === $kind ) {
		$info = @getimagesize( $tmp ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
		if ( $size > GFLAB_IMAGE_BYTES || ! $info || ! in_array( $info[2], array( IMAGETYPE_JPEG, IMAGETYPE_PNG, IMAGETYPE_WEBP ), true ) || $info[0] > 4096 || $info[1] > 4096 || $info[0] < 200 || $info[1] < 200 ) {
			return gflab_error( 'Zdjęcie musi być plikiem JPG, PNG lub WebP do 6 MB.', 400 );
		}
		$editor = wp_get_image_editor( $tmp );
		if ( is_wp_error( $editor ) ) {
			return gflab_error( 'Nie udało się przetworzyć zdjęcia.', 400 );
		}
		$editor->set_quality( 86 );
		$base  = wp_tempnam( 'gflab' );
		$saved = $editor->save( $base . '.jpg', 'image/jpeg' );
		@unlink( $base ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
		if ( is_wp_error( $saved ) ) {
			return gflab_error( 'Nie udało się przetworzyć zdjęcia.', 400 );
		}
		$name = 'gamefields-lab-' . wp_generate_password( 10, false, false ) . '.jpg';
		$id   = media_handle_sideload( array( 'name' => $name, 'tmp_name' => $saved['path'] ), $work_id, 'Galeria Lab' );
	} else {
		$fh   = fopen( $tmp, 'rb' );
		$head = $fh ? fread( $fh, 12 ) : '';
		if ( $fh ) {
			fclose( $fh );
		}
		$mp4  = 'ftyp' === substr( (string) $head, 4, 4 );
		$webm = "\x1A\x45\xDF\xA3" === substr( (string) $head, 0, 4 );
		if ( $size > GFLAB_VIDEO_BYTES || ( ! $mp4 && ! $webm ) ) {
			return gflab_error( 'Film musi być plikiem MP4 lub WebM do 25 MB.', 400 );
		}
		$copy = wp_tempnam( 'gflab' );
		copy( $tmp, $copy );
		$name = 'gamefields-lab-' . wp_generate_password( 10, false, false ) . ( $mp4 ? '.mp4' : '.webm' );
		$id   = media_handle_sideload( array( 'name' => $name, 'tmp_name' => $copy ), $work_id, 'Galeria Lab' );
	}
	if ( is_wp_error( $id ) ) {
		return gflab_error( 'Nie udało się zapisać pliku: ' . $id->get_error_message(), 400 );
	}
	update_post_meta( $id, '_gflab_upload', 1 );
	return (int) $id;
}

/* ---------- REST ---------- */
add_action( 'rest_api_init', function () {
	$ns = 'gflab/v1';
	register_rest_route( $ns, '/config', array(
		'methods'             => 'GET',
		'permission_callback' => '__return_true',
		'callback'            => function () {
			return gflab_nocache( array( 'maxUpload' => (int) min( wp_max_upload_size(), GFLAB_VIDEO_BYTES + GFLAB_MAX_IMAGES * GFLAB_IMAGE_BYTES ), 'maxImages' => GFLAB_MAX_IMAGES, 'modes' => gflab_modes() ) );
		},
	) );
	register_rest_route( $ns, '/works', array(
		array(
			'methods'             => 'GET',
			'permission_callback' => '__return_true',
			'callback'            => 'gflab_rest_list',
		),
		array(
			'methods'             => 'POST',
			'permission_callback' => '__return_true',
			'callback'            => 'gflab_rest_create',
		),
	) );
	register_rest_route( $ns, '/works/(?P<id>[a-f0-9]{16})', array(
		array(
			'methods'             => 'GET',
			'permission_callback' => '__return_true',
			'callback'            => function ( WP_REST_Request $r ) {
				$p = gflab_find( $r['id'] );
				return $p ? gflab_nocache( gflab_item( $p, true ) ) : gflab_error( 'Ta praca została wycofana albo ukryta.', 404 );
			},
		),
		array(
			'methods'             => 'DELETE',
			'permission_callback' => '__return_true',
			'callback'            => function ( WP_REST_Request $r ) {
				if ( ! gflab_same_origin( $r ) ) {
					return gflab_error( 'Niedozwolone źródło.', 403 );
				}
				$p   = gflab_find( $r['id'], true );
				$key = (string) $r->get_param( 'key' );
				if ( ! $p ) {
					return gflab_error( 'Ta praca została już wycofana.', 404 );
				}
				if ( ! preg_match( '/^[a-f0-9]{40}$/', $key ) || ! hash_equals( (string) get_post_meta( $p->ID, '_gflab_key', true ), hash( 'sha256', $key ) ) ) {
					return gflab_error( 'Brak uprawnienia do wycofania tej pracy.', 403 );
				}
				wp_delete_post( $p->ID, true );
				return gflab_nocache( array( 'deleted' => true ) );
			},
		),
	) );
	register_rest_route( $ns, '/works/(?P<id>[a-f0-9]{16})/like', array(
		'methods'             => array( 'POST', 'DELETE' ),
		'permission_callback' => '__return_true',
		'callback'            => function ( WP_REST_Request $r ) {
			if ( ! gflab_same_origin( $r ) ) {
				return gflab_error( 'Niedozwolone źródło.', 403 );
			}
			$p = gflab_find( $r['id'] );
			if ( ! $p ) {
				return gflab_error( 'Ta praca została wycofana.', 404 );
			}
			$me     = gflab_network();
			$voters = (array) get_post_meta( $p->ID, '_gflab_voters', true );
			$has    = in_array( $me, $voters, true );
			if ( 'POST' === $r->get_method() && ! $has ) {
				$rate = 'gflab_likes_' . substr( $me, 0, 24 );
				$n    = (int) get_transient( $rate );
				if ( $n >= 60 ) {
					return gflab_error( 'Za dużo polubień naraz. Spróbuj za chwilę.', 429 );
				}
				set_transient( $rate, $n + 1, HOUR_IN_SECONDS );
				$voters[] = $me;
			} elseif ( 'DELETE' === $r->get_method() && $has ) {
				$voters = array_values( array_diff( $voters, array( $me ) ) );
			}
			$voters = array_slice( array_values( array_unique( array_filter( $voters, 'is_string' ) ) ), -5000 );
			update_post_meta( $p->ID, '_gflab_voters', $voters );
			update_post_meta( $p->ID, '_gflab_likes', count( $voters ) );
			return gflab_nocache( array( 'liked' => 'POST' === $r->get_method(), 'likes' => count( $voters ) ) );
		},
	) );
	register_rest_route( $ns, '/works/(?P<id>[a-f0-9]{16})/remix', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => function ( WP_REST_Request $r ) {
			$p = gflab_find( $r['id'] );
			if ( ! $p || ! gflab_same_origin( $r ) ) {
				return gflab_error( 'Nie znaleziono pracy.', 404 );
			}
			$me  = gflab_network();
			$who = (array) get_post_meta( $p->ID, '_gflab_remixers', true );
			if ( ! in_array( $me, $who, true ) ) {
				$who[] = $me;
				update_post_meta( $p->ID, '_gflab_remixers', array_slice( $who, -5000 ) );
				update_post_meta( $p->ID, '_gflab_remixes', (int) get_post_meta( $p->ID, '_gflab_remixes', true ) + 1 );
			}
			return gflab_nocache( gflab_item( $p, true ) );
		},
	) );
	register_rest_route( $ns, '/works/(?P<id>[a-f0-9]{16})/report', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => function ( WP_REST_Request $r ) {
			$p = gflab_find( $r['id'] );
			if ( ! $p || ! gflab_same_origin( $r ) ) {
				return gflab_error( 'Nie znaleziono pracy.', 404 );
			}
			$me  = gflab_network();
			$who = (array) get_post_meta( $p->ID, '_gflab_reporters', true );
			if ( ! in_array( $me, $who, true ) ) {
				$who[] = $me;
				update_post_meta( $p->ID, '_gflab_reporters', $who );
				update_post_meta( $p->ID, '_gflab_reports', count( $who ) );
				$reason = gflab_clean_text( $r->get_param( 'reason' ), 200 );
				$hidden = count( $who ) >= 3;
				if ( $hidden ) {
					wp_update_post( array( 'ID' => $p->ID, 'post_status' => 'draft' ) );
				}
				wp_mail(
					get_option( 'admin_email' ),
					( $hidden ? '[Galeria Lab] Praca ukryta po zgłoszeniach: ' : '[Galeria Lab] Zgłoszenie pracy: ' ) . get_the_title( $p ),
					"Praca: " . get_the_title( $p ) . "\nZgłoszeń: " . count( $who ) . "\nPowód: " . ( $reason ? $reason : '—' ) . "\n\nPodgląd: " . gflab_work_url( $p->ID ) . "\nModeracja: " . admin_url( 'post.php?post=' . $p->ID . '&action=edit' )
				);
			}
			return gflab_nocache( array( 'reported' => true ) );
		},
	) );
	register_rest_route( $ns, '/asset', array(
		'methods'             => 'GET',
		'permission_callback' => '__return_true',
		'callback'            => 'gflab_rest_asset',
	) );
} );

function gflab_rest_list( WP_REST_Request $r ) {
	$page = max( 1, min( 500, absint( $r->get_param( 'page' ) ?: 1 ) ) );
	$mode = (string) $r->get_param( 'mode' );
	$args = array(
		'post_type'      => 'gf_lab_work',
		'post_status'    => 'publish',
		'posts_per_page' => 12,
		'paged'          => $page,
	);
	if ( $mode && isset( gflab_modes()[ $mode ] ) ) {
		$args['meta_query'] = array( array( 'key' => '_gflab_mode', 'value' => $mode ) );
	}
	if ( 'top' === $r->get_param( 'sort' ) ) {
		$args['meta_key'] = '_gflab_likes';
		$args['orderby']  = array( 'meta_value_num' => 'DESC', 'date' => 'DESC' );
	}
	$q = new WP_Query( $args );
	return gflab_nocache( array(
		'items' => array_map( 'gflab_item', $q->posts ),
		'page'  => $page,
		'pages' => max( 1, (int) $q->max_num_pages ),
		'total' => (int) $q->found_posts,
	) );
}

function gflab_rest_create( WP_REST_Request $r ) {
	if ( ! gflab_same_origin( $r ) ) {
		return gflab_error( 'Niedozwolone źródło.', 403 );
	}
	if ( '1' !== (string) $r->get_param( 'accept' ) ) {
		return gflab_error( 'Potwierdź publikację w Galerii Lab.', 400 );
	}
	$mode = (string) $r->get_param( 'mode' );
	if ( ! isset( gflab_modes()[ $mode ] ) ) {
		return gflab_error( 'Nieznany rodzaj przestrzeni.', 400 );
	}
	$arena = 'panna' === $mode && in_array( (string) $r->get_param( 'arena' ), array( 'circle-cage-1', 'p1', 'o1' ), true ) ? (string) $r->get_param( 'arena' ) : '';
	$state = gflab_clean_state( $r->get_param( 'state' ) );
	if ( null === $state ) {
		return gflab_error( 'Projekt jest nieprawidłowy albo zbyt duży.', 400 );
	}
	$title    = gflab_clean_text( $r->get_param( 'title' ), 60 );
	$nickname = gflab_clean_text( $r->get_param( 'nickname' ), 24 );
	if ( false === $title || false === $nickname ) {
		return gflab_error( 'Podpis i pseudonim nie mogą zawierać linków ani adresów.', 400 );
	}
	if ( $nickname && mb_strlen( $nickname ) < 2 ) {
		return gflab_error( 'Pseudonim: od 2 do 24 znaków.', 400 );
	}
	$files  = $r->get_file_params();
	$images = array();
	for ( $i = 0; $i < GFLAB_MAX_IMAGES; $i++ ) {
		if ( ! empty( $files[ 'image' . $i ] ) ) {
			$images[] = $files[ 'image' . $i ];
		}
	}
	if ( ! $images ) {
		return gflab_error( 'Dodaj przynajmniej jedno zdjęcie.', 400 );
	}

	// Rate limit: 3 per 10 minutes, 12 per day, per network.
	$net   = gflab_network();
	$short = 'gflab_pub_s_' . substr( $net, 0, 24 );
	$day   = 'gflab_pub_d_' . substr( $net, 0, 24 );
	if ( (int) get_transient( $short ) >= 3 || (int) get_transient( $day ) >= 12 ) {
		return gflab_error( 'Opublikowano już kilka prac z tej sieci. Spróbuj za kilka minut.', 429 );
	}
	set_transient( $short, (int) get_transient( $short ) + 1, 10 * MINUTE_IN_SECONDS );
	set_transient( $day, (int) get_transient( $day ) + 1, DAY_IN_SECONDS );

	$modes = gflab_modes();
	$id    = wp_insert_post( array(
		'post_type'   => 'gf_lab_work',
		'post_status' => 'draft',
		'post_title'  => $title ? $title : 'Przestrzeń ' . $modes[ $mode ],
	), true );
	if ( is_wp_error( $id ) ) {
		return gflab_error( 'Nie udało się zapisać. Spróbuj ponownie.', 503 );
	}
	$atts = array();
	foreach ( $images as $file ) {
		$att = gflab_store_file( $file, $id, 'image' );
		if ( is_wp_error( $att ) ) {
			wp_delete_post( $id, true );
			return $att;
		}
		$atts[] = $att;
	}
	$video = 0;
	if ( ! empty( $files['video'] ) ) {
		$video = gflab_store_file( $files['video'], $id, 'video' );
		if ( is_wp_error( $video ) ) {
			wp_delete_post( $id, true );
			return $video;
		}
	}
	$describe = json_decode( (string) $r->get_param( 'describe' ), true );
	$describe = is_array( $describe ) ? array(
		'pattern' => gflab_clean_text( $describe['pattern'] ?? '', 60 ) ?: '',
		'palette' => gflab_clean_text( $describe['palette'] ?? '', 60 ) ?: '',
		'colors'  => array_slice( array_values( array_filter( (array) ( $describe['colors'] ?? array() ), function ( $c ) { return is_string( $c ) && preg_match( '/^#[0-9a-f]{6}$/i', $c ); } ) ), 0, 6 ),
	) : array();
	$uid = bin2hex( random_bytes( 8 ) );
	$key = bin2hex( random_bytes( 20 ) );
	update_post_meta( $id, '_gflab_uid', $uid );
	update_post_meta( $id, '_gflab_key', hash( 'sha256', $key ) );
	update_post_meta( $id, '_gflab_mode', $mode );
	update_post_meta( $id, '_gflab_arena', $arena );
	update_post_meta( $id, '_gflab_state', wp_slash( $state ) );
	update_post_meta( $id, '_gflab_describe', wp_slash( wp_json_encode( $describe ) ) );
	update_post_meta( $id, '_gflab_nickname', $nickname ? $nickname : '' );
	update_post_meta( $id, '_gflab_social', '1' === (string) $r->get_param( 'social' ) ? 1 : 0 );
	update_post_meta( $id, '_gflab_images', $atts );
	update_post_meta( $id, '_gflab_video', $video );
	update_post_meta( $id, '_gflab_likes', 0 );
	update_post_meta( $id, '_gflab_remixes', 0 );
	update_post_meta( $id, '_gflab_reports', 0 );
	update_post_meta( $id, '_gflab_net', $net );
	set_post_thumbnail( $id, $atts[0] );
	wp_update_post( array( 'ID' => $id, 'post_status' => 'publish' ) );
	$post = get_post( $id );
	return gflab_nocache( new WP_REST_Response( array_merge( gflab_item( $post ), array( 'key' => $key ) ), 201 ) );
}

/** Studio 3D data for the Lab (no CORS on the Studio host): fetched once, kept in uploads/gf-lab-mirror. */
function gflab_rest_asset( WP_REST_Request $r ) {
	$p = (string) $r->get_param( 'p' );
	if ( ! preg_match( '#^arenas/[a-z0-9-]+\.(json|glb)$#', $p ) ) {
		return gflab_error( 'Nie znaleziono.', 404 );
	}
	$dir  = trailingslashit( wp_upload_dir()['basedir'] ) . 'gf-lab-mirror/';
	$file = $dir . str_replace( '/', '__', $p );
	if ( ! file_exists( $file ) ) {
		wp_mkdir_p( $dir );
		if ( ! file_exists( $dir . 'index.html' ) ) {
			file_put_contents( $dir . 'index.html', '' );
		}
		$tmp = $file . '.' . wp_generate_password( 6, false, false ) . '.part';
		$res = wp_remote_get( GFLAB_STUDIO . $p, array( 'timeout' => 90, 'stream' => true, 'filename' => $tmp, 'limit_response_size' => 60 * 1048576 ) );
		if ( is_wp_error( $res ) || 200 !== (int) wp_remote_retrieve_response_code( $res ) || ! filesize( $tmp ) ) {
			@unlink( $tmp ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
			return gflab_error( 'Model 3D jest chwilowo niedostępny.', 502 );
		}
		rename( $tmp, $file );
	}
	$types = array( 'json' => 'application/json', 'glb' => 'model/gltf-binary' );
	$ext   = pathinfo( $p, PATHINFO_EXTENSION );
	if ( function_exists( 'do_action' ) ) {
		do_action( 'litespeed_control_set_nocache', 'gamefields lab asset streamed by php' );
	}
	while ( ob_get_level() ) {
		ob_end_clean();
	}
	header( 'Content-Type: ' . $types[ $ext ] );
	header( 'Content-Length: ' . filesize( $file ) );
	header( 'Cache-Control: public, max-age=604800' );
	header( 'X-Content-Type-Options: nosniff' );
	readfile( $file );
	exit;
}

/* ---------- pages ---------- */

/* The Lab is served by this theme (same origin as the gallery). Links and embeds of the Studio host's Lab in the
   content of pages (Lab 5310, Wild Bloom 5408, the homepage block) open the theme copy. */
function gflab_rewrite( $content ) {
	if ( ! is_string( $content ) || false === strpos( $content, 'gamefields-studio.ryhfs90.chatgpt.site/gamefields-lab/' ) ) {
		return $content;
	}
	return preg_replace( '#https://gamefields-studio\.ryhfs90\.chatgpt\.site/gamefields-lab/(?:index\.html)?(?:\?v=\d+)?(?:&\#038;|&amp;|&|\?)?#', gflab_lab_url() . '?v=wp6&' . gflab_forward_query(), $content );
}

/* Links like /gamefields-lab/?sport=futsal (sport pages) open the creator in that mode: the page passes the known
   parameters on to the embedded Lab. Only values the Lab knows are forwarded. */
function gflab_forward_query() {
	if ( ! is_page( 5310 ) ) {
		return '';
	}
	$q     = array();
	$sport = isset( $_GET['sport'] ) ? sanitize_key( wp_unslash( $_GET['sport'] ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification
	$arena = isset( $_GET['arena'] ) ? sanitize_key( wp_unslash( $_GET['arena'] ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification
	$collection = isset( $_GET['collection'] ) ? sanitize_key( wp_unslash( $_GET['collection'] ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification
	if ( in_array( $collection, array( 'wild-bloom', 'optical-motion' ), true ) ) {
		$q['collection'] = $collection;
		return esc_attr( http_build_query( $q ) ) . '&amp;';
	}
	if ( $sport && isset( gflab_modes()[ $sport ] ) && ! in_array( $sport, array( 'wild-bloom', 'optical-motion' ), true ) ) {
		$q['sport'] = $sport;
		if ( 'panna' === $sport && in_array( $arena, array( 'circle-cage-1', 'p1', 'o1' ), true ) ) {
			$q['arena'] = $arena;
		}
	}
	return $q ? esc_attr( http_build_query( $q ) ) . '&amp;' : '';
}
add_filter( 'the_content', 'gflab_rewrite', 30 );
add_filter( 'elementor/frontend/the_content', 'gflab_rewrite' );

/* Galeria Lab under the creator: on the Lab page (all works) and on Wild Bloom (Wild Bloom works). */
function gflab_gallery_pages() {
	return array( 5310 => '', 5408 => 'wild-bloom' );
}
add_filter( 'the_content', function ( $content ) {
	if ( ! is_singular( 'page' ) || ! in_the_loop() || ! is_main_query() ) {
		return $content;
	}
	if ( false !== strpos( $content, 'data-gflab-gallery-here' ) ) {
		return gflab_gallery_placeholders( $content );
	}
	$pages = gflab_gallery_pages();
	$id    = get_queried_object_id();
	if ( ! array_key_exists( $id, $pages ) ) {
		return $content;
	}
	return $content . gflab_gallery_markup( $pages[ $id ] );
}, 40 );

/* Any page can show the gallery where its content has <div data-gflab-gallery-here></div>,
   optionally with data-mode="panna" (a sport from gflab_modes()) and data-sort="top" (Najlepsze first). */
function gflab_gallery_has_placeholder() {
	$post = is_singular( 'page' ) ? get_post( get_queried_object_id() ) : null;
	return $post && false !== strpos( (string) $post->post_content, 'data-gflab-gallery-here' );
}
function gflab_gallery_placeholders( $content ) {
	$done = false;
	return preg_replace_callback( '#<div\s+data-gflab-gallery-here([^>]*)>\s*</div>#', function ( $m ) use ( &$done ) {
		if ( $done ) {
			return '';
		}
		$done = true;
		$mode = preg_match( '#data-mode="([a-z0-9-]+)"#', $m[1], $x ) && isset( gflab_modes()[ $x[1] ] ) ? $x[1] : '';
		$sort = preg_match( '#data-sort="top"#', $m[1] ) ? 'top' : 'new';
		return gflab_gallery_markup( $mode, $sort );
	}, $content );
}

function gflab_gallery_markup( $mode = '', $sort = 'new' ) {
	$modes = gflab_modes();
	$opts  = '<option value="">Wszystkie</option>';
	foreach ( $modes as $k => $v ) {
		$opts .= '<option value="' . esc_attr( $k ) . '"' . selected( $mode, $k, false ) . '>' . esc_html( $v ) . '</option>';
	}
	return '<section id="galeria-lab" class="gflab-gallery" data-gflab-gallery data-mode="' . esc_attr( $mode ) . '" data-sort="' . esc_attr( $sort ) . '" data-lab="' . esc_url( gflab_lab_url() ) . '" aria-labelledby="gflab-gallery-title">'
		. '<div class="gflab-head"><div><p class="gflab-k">Galeria Lab · społeczność</p><h2 id="gflab-gallery-title">Przestrzenie stworzone przez Was</h2>'
		. '<p class="gflab-intro">Zdjęcia i filmy z projektów zrobionych w Gamefields Lab. Zrób własne: w kreatorze kliknij <b>📸 Zdjęcia i film</b>, a potem „Opublikuj w Galerii Lab”. Każdy projekt możesz otworzyć jako punkt wyjścia dla swojej przestrzeni.</p></div>'
		. '<div class="gflab-filters"><label>Sport <select data-gflab-mode>' . $opts . '</select></label>'
		. '<div class="gflab-sort" role="group" aria-label="Kolejność"><button type="button" data-sort="new" aria-pressed="' . ( 'top' === $sort ? 'false' : 'true' ) . '">Najnowsze</button><button type="button" data-sort="top" aria-pressed="' . ( 'top' === $sort ? 'true' : 'false' ) . '">Najlepsze</button></div></div></div>'
		. '<div class="gflab-grid" data-gflab-grid aria-live="polite"><p class="gflab-empty">Ładuję galerię…</p></div>'
		. '<div class="gflab-more"><button type="button" data-gflab-more hidden>Pokaż więcej</button></div>'
		. '<p class="gflab-note">Prace publikują odwiedzający; widoczne od razu. Zauważyłeś coś niewłaściwego? Użyj „Zgłoś” przy pracy. Wizualizacje są koncepcyjne.</p>'
		. '</section>';
}

add_action( 'wp_enqueue_scripts', function () {
	if ( ! is_singular( 'page' ) || ( ! array_key_exists( get_queried_object_id(), gflab_gallery_pages() ) && ! gflab_gallery_has_placeholder() ) ) {
		return;
	}
	$v = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'gflab-gallery', get_template_directory_uri() . '/assets/css/gf-lab-gallery.css', array(), $v );
	wp_enqueue_script( 'gflab-gallery', get_template_directory_uri() . '/assets/js/gf-lab-gallery.js', array(), $v, array( 'in_footer' => true, 'strategy' => 'defer' ) );
	wp_localize_script( 'gflab-gallery', 'GFLabGallery', array( 'api' => esc_url_raw( rest_url( 'gflab/v1/' ) ), 'lab' => gflab_lab_url(), 'page' => get_permalink( get_queried_object_id() ) ) );
} );

/* A shared work link shows its photo and title in social previews. */
function gflab_shared_work() {
	static $work = false;
	if ( false === $work ) {
		$work = ( isset( $_GET['praca'] ) && is_singular( 'page' ) ) ? gflab_find( sanitize_key( wp_unslash( $_GET['praca'] ) ) ) : null;
	}
	return $work;
}
add_filter( 'wpseo_opengraph_image', function ( $url ) {
	$w = gflab_shared_work();
	return $w && has_post_thumbnail( $w ) ? (string) get_the_post_thumbnail_url( $w, 'full' ) : $url;
}, 20 );
add_filter( 'wpseo_twitter_image', function ( $url ) {
	$w = gflab_shared_work();
	return $w && has_post_thumbnail( $w ) ? (string) get_the_post_thumbnail_url( $w, 'full' ) : $url;
}, 20 );
add_filter( 'wpseo_opengraph_title', function ( $t ) {
	$w = gflab_shared_work();
	return $w ? get_the_title( $w ) . ' · Galeria Gamefields Lab' : $t;
}, 20 );
add_filter( 'wpseo_opengraph_desc', function ( $d ) {
	$w = gflab_shared_work();
	if ( ! $w ) {
		return $d;
	}
	$nick = (string) get_post_meta( $w->ID, '_gflab_nickname', true );
	return ( $nick ? $nick . ' zaprojektował(a)' : 'Zaprojektowano' ) . ' tę przestrzeń w Gamefields Lab. Zobacz zdjęcia i film, a potem stwórz własną.';
}, 20 );
add_filter( 'wpseo_opengraph_url', function ( $u ) {
	$w = gflab_shared_work();
	return $w ? add_query_arg( 'praca', gflab_public_id( $w->ID ), $u ) : $u;
}, 20 );
