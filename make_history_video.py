
def make_images(prompts):
    from openai import BadRequestError

    print(f'Using image model: {IMAGE_MODEL}', flush=True)

    for i, prompt in enumerate(prompts, 1):
        print(f'Generating historical scene {i}/8', flush=True)

        path = OUT / f'scene_{i:02}.png'

        p = (
            'Educational historical documentary reconstruction. '
            'Photorealistic cinematic photography. '
            'Historically accurate architecture, clothing and materials. '
            'Natural lighting and realistic atmosphere. '
            'Peaceful, non-graphic historical imagery. '
            'No violence, blood, injuries, dead bodies or gore. '
            'No captions, logos, watermarks or text. '
            'Vertical portrait composition. '
            'Scene: ' + prompt
        )

        try:
            result = client.images.generate(
                model=IMAGE_MODEL,
                prompt=p,
                size='1024x1536',
                quality='medium',
                n=1
            )

        except BadRequestError as exc:
            error_text = str(exc).lower()

            if not any(term in error_text for term in (
                'safety',
                'violence',
                'content_policy',
                'moderation'
            )):
                raise

            print(
                f'Scene {i}/8 rejected by safety system. '
                'Replacing with a peaceful museum illustration.',
                flush=True
            )

            safe_prompt = (
                'Photorealistic educational museum exhibit. '
                'A peaceful gallery displaying antique pottery, '
                'historical textiles, architectural models and '
                'ancient everyday household objects. '
                'Warm cinematic museum lighting, realistic materials, '
                'high detail, documentary photography. '
                'No people, weapons, violence, injuries or blood. '
                'No captions, logos or readable text. '
                'Vertical portrait composition.'
            )

            result = client.images.generate(
                model=IMAGE_MODEL,
                prompt=safe_prompt,
                size='1024x1536',
                quality='medium',
                n=1
            )

        encoded = result.data[0].b64_json

        if not encoded:
            raise ValueError(f'No image data for scene {i}')

        path.write_bytes(base64.b64decode(encoded))

        print(f'Scene {i}/8 completed', flush=True)
