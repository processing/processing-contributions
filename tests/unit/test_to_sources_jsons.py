from scripts.to_sources_jsons import to_sources_dict


def test_author_links_in_sources(valid_properties_data):
    contribution = {
        **valid_properties_data,
        'source': 'https://example.org/library.txt',
        'type': 'library',
        'download': 'https://example.org/library.zip',
        'authors': '[A](a+lib@example.org), [B](www.example.org/b), '
                   '[C](mailto:c@example.org), [D](https://example.org/@d)',
    }

    assert to_sources_dict(contribution)['authors'] == [
        '[A](mailto:a+lib@example.org), [B](https://www.example.org/b), '
        '[C](mailto:c@example.org), [D](https://example.org/@d)'
    ]
