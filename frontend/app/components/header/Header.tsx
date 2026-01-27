import { View, Text, StyleProp, ViewStyle, TextStyle, Image, TouchableOpacity } from 'react-native';
import { styles } from './HeaderStyle';
import { Ionicons } from '@expo/vector-icons';
import { Colors } from '../../../constants';

export default function Header( { title, style, textStyle }: { title: string, style: StyleProp<ViewStyle>, textStyle: StyleProp<TextStyle> } ) {
    return (
        <View style={[styles.container, style]}>
            <View style={styles.logoContainer}>
                <Image source={require('../../../assets/icon.png')} style={styles.logo} />
                <Text style={[styles.title, textStyle]}>{title}</Text>
            </View>
            <View style={styles.actions}>
                <TouchableOpacity style={styles.actionButton}>
                    <Ionicons name="search" size={24} color={Colors.primary} />
                </TouchableOpacity>
                <TouchableOpacity style={styles.actionButton}>
                    <Ionicons name="notifications" size={24} color={Colors.primary} />
                </TouchableOpacity>
            </View>
        </View>
    )
}