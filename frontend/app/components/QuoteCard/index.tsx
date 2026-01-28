import React from 'react';
import {
  View,
  Text,
  Image,
  TouchableOpacity,
  ImageSourcePropType,
} from 'react-native';
import { styles } from './styles';
import { QuoteCardProps } from './types';

/**
 * QuoteCard - Composant affichant une citation avec auteur, date et profil
 * @component
 * @param {QuoteCardProps} props - Les props du composant
 * @param {string} props.text - Le texte de la citation
 * @param {string} props.author - Le nom de l'auteur
 * @param {string} props.date - La date de la citation
 * @param {string} props.profileUrl - L'URL de l'image de profil
 * @param {Function} [props.onProfilePress] - Callback optionnel au clic sur le profil
 * @returns {React.ReactElement} Le composant QuoteCard
 */
const QuoteCard: React.FC<QuoteCardProps> = ({
  text,
  author,
  date,
  profileUrl,
  onProfilePress,
}) => {
  // Gérer l'affichage de l'image de profil
  const getProfileImage = (): ImageSourcePropType => {
    if (profileUrl && profileUrl.trim()) {
      return { uri: profileUrl };
    }
    // Image par défaut si pas d'URL
    return require('../../../assets/default-profile.png');
  };

  return (
    <View style={styles.container}>
      {/* Contenu principal (Citation + Infos auteur) */}
      <View style={styles.contentContainer}>
        {/* Icône de guillemet */}
        <Text style={styles.quoteIcon}>❝</Text>

        {/* Texte de la citation */}
        <Text style={styles.quoteText}>{text}</Text>

        {/* Section auteur et date */}
        <View style={styles.footerContainer}>
          <Text style={styles.authorPrefix}>—</Text>
          <Text style={styles.authorName}>{author}</Text>
        </View>
      </View>

      {/* Avatar circulaire à droite */}
      <TouchableOpacity
        style={styles.profileButton}
        onPress={onProfilePress}
        disabled={!onProfilePress}
      >
        <Image
          source={getProfileImage()}
          style={styles.profileImage}
          onError={() => console.log('Erreur chargement image profil')}
        />
      </TouchableOpacity>
    </View>
  );
};

export default QuoteCard;
